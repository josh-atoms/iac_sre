variable "dc_name" {
  type        = string
  description = "Name prefix for the data center resources"
}

variable "base_ip" {
  type        = string
  description = "The first three octets of the subnet (e.g., 192.168.122)"
}

variable "base_volume_id" {
  type        = string
  description = "The ID of the base OS image volume"
}