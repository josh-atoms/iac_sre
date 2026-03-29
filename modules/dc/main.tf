terraform {
  required_providers {
    libvirt = {
      source = "dmacvicar/libvirt"
    }
  }
}

# Create a dedicated Virtual Network for this Data Center
resource "libvirt_network" "dc_network" {
  name      = "${var.dc_name}-net"
  mode      = "nat"
  domain    = "${var.dc_name}.local"
  addresses = ["${var.base_ip}.0/24"] # This creates the .1 gateway on your host
  autostart = true

  dns {
    enabled = true
  }
}

# Cloud-init for Servers
resource "libvirt_cloudinit_disk" "server_init" {
  name = "${var.dc_name}-server-init.iso"
  user_data = templatefile("${path.module}/cloud_init.tftpl", {
    telemetry_name   = "server_telemetry"
    telemetry_script = file("${path.module}/scripts/server_telemetry.py")
  })
}

# Cloud-init for PDU
resource "libvirt_cloudinit_disk" "pdu_init" {
  name = "${var.dc_name}-pdu-init.iso"
  user_data = templatefile("${path.module}/cloud_init.tftpl", {
    telemetry_name   = "pdu_telemetry"
    telemetry_script = file("${path.module}/scripts/pdu_telemetry.py")
  })
}

# Cloud-init for CDU
resource "libvirt_cloudinit_disk" "cdu_init" {
  name = "${var.dc_name}-cdu-init.iso"
  user_data = templatefile("${path.module}/cloud_init.tftpl", {
    telemetry_name   = "cdu_telemetry"
    telemetry_script = file("${path.module}/scripts/cdu_telemetry.py")
  })
}

# Create unique disks for the 3 servers (App1, App2)
resource "libvirt_volume" "server_disk" {
  count = 2
  name = "${var.dc_name}-server-disk-0${count.index + 1}"
  base_volume_id = var.base_volume_id
  size = 2147483648 # 2GB (Thin provisioned)
}

# Defining the virtual servers
resource "libvirt_domain" "servers" {
  count  = 2
  name   = "${var.dc_name}-node-0${count.index + 1}"
  memory = "256"
  vcpu   = 1

  cloudinit = libvirt_cloudinit_disk.server_init.id

  network_interface {
    network_name = libvirt_network.dc_network.name
    addresses = ["${var.base_ip}.${10 + count.index}"]
    mac = "52:54:00:${format("%02X", split(".", var.base_ip)[2])}:00:${format("%02X", 10 + count.index)}"
  }

  disk {
    volume_id = libvirt_volume.server_disk[count.index].id
  }

  console {
    type = "pty"
    target_port = "0"
    target_type = "serial"
  }
}


# Defining the infrastructure (PDU and CDU)
resource "libvirt_volume" "infra_disk" {
  for_each = toset(["pdu", "cdu"])
  name = "${var.dc_name}-${each.key}-disk"
  base_volume_id = var.base_volume_id
  size = 2147483648 # 2GB (Thin provisioned)
}


resource "libvirt_domain" "infra" {
  for_each = toset(["pdu", "cdu"])
  name = "${var.dc_name}-${each.key}"
  memory = "256"
  vcpu = 1

  cloudinit = each.key == "pdu" ? libvirt_cloudinit_disk.pdu_init.id : libvirt_cloudinit_disk.cdu_init.id

  network_interface {
    network_name = libvirt_network.dc_network.name
    addresses    = ["${var.base_ip}.${each.key == "pdu" ? 50 : 60}"]
    mac = "52:54:00:${format("%02X", split(".", var.base_ip)[2])}:00:${format("%02X", each.key == "pdu" ? 50 : 60)}"
  }

  console {
    type = "pty"
    target_port = "0"
    target_type = "serial"
  }

  disk {
    volume_id = libvirt_volume.infra_disk[each.key].id
  }
}
