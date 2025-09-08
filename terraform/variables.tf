variable "location" {
  description = "Azure region to deploy resources in"
  type        = string
  default     = "eastus"
}

variable "resource_group_name" {
  description = "Resource group where resources will be deployed"
  type        = string
}

variable "vnet_name" {
  description = "Name of the VNET"
  type        = string
  default     = "my-vnet"
}

# TODO: Add additional variables if needed (e.g., subnet names, address spaces)
