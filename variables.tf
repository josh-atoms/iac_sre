variable "libvirt_uri" {
  type        = string
  default     = "qemu:///system"
  description = "The connection URI for the Libvirt provider on Fedora"
}

variable "alpine_image_url" {
  type        = string
  default     = "https://dl-cdn.alpinelinux.org/alpine/v3.21/releases/cloud/nocloud_alpine-3.21.2-x86_64-bios-cloudinit-r0.qcow2"
  description = "The URL for the lightweight Alpine Cloud image"
}

variable "dc_east_subnet" {
  type    = string
  default = "192.168.122" # Standard Libvirt default bridge
}

variable "dc_west_subnet" {
  type    = string
  default = "192.168.123" # A second subnet for the West DC
}