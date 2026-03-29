terraform {
  required_providers {
    libvirt = {
      source = "dmacvicar/libvirt"
      version = "~> 0.8.1"
    }
  }
}

provider "libvirt" {
  uri = var.libvirt_uri
}

resource "libvirt_volume" "alpine_base" {
  name   = "alpine-base-v3.19"
  source = var.alpine_image_url
  pool   = "default"
}

module "dc_east" {
  source         = "./modules/dc"
  dc_name        = "dc-east"
  base_ip        = var.dc_east_subnet
  base_volume_id = libvirt_volume.alpine_base.id
}

module "dc_west" {
  source         = "./modules/dc"
  dc_name        = "dc-west"
  base_ip        = var.dc_west_subnet
  base_volume_id = libvirt_volume.alpine_base.id
}