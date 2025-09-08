# TODO: Define a VNET resource
# Example (replace with your own values / variables):
# resource "azurerm_virtual_network" "main" {
#   name                = "my-vnet"
#   address_space       = ["10.0.0.0/16"]
#   location            = var.location
#   resource_group_name = var.resource_group_name
# }

# TODO: Define two subnets
# - One for App Service integration
# - One for Azure SQL

# TODO: Define NSGs for each subnet
# - Allow only App Service subnet to connect to SQL subnet
# - Deny public inbound access by default
