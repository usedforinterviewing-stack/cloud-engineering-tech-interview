"""
Cloud Engineering Technical Interview - Python Exercise

Task:
Write a script that connects to Azure and lists all Virtual Machines (VMs)
in a subscription that are tagged with 'Environment=Prod'.

Requirements:
1. Authenticate with Azure.
2. Query all VMs in the subscription.
3. Filter only VMs where the tag 'Environment=Prod' exists.
4. Print the results in a readable table format.

Bonus (if time allows):
- Save results to a CSV file.
- Add error handling for authentication or if no VMs are found.

Guidelines:
- You may use the Azure Python SDK (azure-mgmt-compute) or pseudocode if you don’t recall exact syntax.
- Focus on clarity and structure over completeness.
- Think aloud and explain how you’d expand this script for multiple subscriptions or landing zones.
"""

# TODO: import necessary Azure libraries
# from azure.identity import DefaultAzureCredential
# from azure.mgmt.compute import ComputeManagementClient

def main():
    # TODO: authenticate with Azure
    # credential = DefaultAzureCredential()
    # subscription_id = "<your-subscription-id>"
    # compute_client = ComputeManagementClient(credential, subscription_id)

    # TODO: list all VMs in subscription
    # for vm in compute_client.virtual_machines.list_all():
    #     # TODO: filter by tag
    #     if vm.tags and vm.tags.get("Environment") == "Prod":
    #         print(f"VM Name: {vm.name}, Location: {vm.location}")

    # Placeholder so file runs without error
    print("TODO: Implement Azure VM query and filter by 'Environment=Prod' tag")

if __name__ == "__main__":
    main()
