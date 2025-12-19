# 🔐 Azure Commands - Get Vault, Endpoints, and Resources

## 📋 Quick Commands

### 1️⃣ Get Azure Key Vault Secrets
```powershell
# Login to Azure first
az login

# List all Key Vaults
az keyvault list --output table

# Get specific vault details
az keyvault show --name YOUR_VAULT_NAME

# List all secrets in a vault
az keyvault secret list --vault-name YOUR_VAULT_NAME --output table

# Get a specific secret value
az keyvault secret show --vault-name YOUR_VAULT_NAME --name SECRET_NAME --query value -o tsv
```

---

### 2️⃣ Get Azure Endpoints
```powershell
# List all resource groups
az group list --output table

# List all resources
az resource list --output table

# Get all endpoints in a resource group
az resource list --resource-group YOUR_RG_NAME --query "[].{Name:name, Type:type, Location:location}" -o table

# Get web app endpoints
az webapp list --query "[].{Name:name, URL:defaultHostName}" -o table

# Get function app endpoints
az functionapp list --query "[].{Name:name, URL:defaultHostName}" -o table

# Get storage account endpoints
az storage account list --query "[].{Name:name, PrimaryEndpoint:primaryEndpoints.blob}" -o table

# Get storage accounts with their resource groups
az storage account list --query "[].{Name:name, ResourceGroup:resourceGroup}" -o table

# Get detailed info for specific storage account
az storage account show --name stgratechcometweb --resource-group rg-cometx-prod
az storage account show --name gratechstorage1624 --resource-group rg-cometx-prod
```

---

### 3️⃣ Get All Important Info at Once
```powershell
# Run this script to get everything!

Write-Host "🔍 Getting Azure Information..." -ForegroundColor Cyan

# 1. Account Info
Write-Host "`n📊 Account Info:" -ForegroundColor Yellow
az account show --query "{Subscription:name, SubscriptionId:id, TenantId:tenantId}" -o table

# 2. Resource Groups
Write-Host "`n📦 Resource Groups:" -ForegroundColor Yellow
az group list --query "[].{Name:name, Location:location}" -o table

# 3. Key Vaults
Write-Host "`n🔐 Key Vaults:" -ForegroundColor Yellow
az keyvault list --query "[].{Name:name, Location:location, ResourceGroup:resourceGroup}" -o table

# 4. Web Apps
Write-Host "`n🌐 Web Apps:" -ForegroundColor Yellow
az webapp list --query "[].{Name:name, URL:defaultHostName, State:state}" -o table

# 5. Storage Accounts
Write-Host "`n💾 Storage Accounts:" -ForegroundColor Yellow
az storage account list --query "[].{Name:name, Location:location, Kind:kind}" -o table

# 6. Container Instances
Write-Host "`n🐳 Container Groups:" -ForegroundColor Yellow
az container list --query "[].{Name:name, Location:location, State:provisioningState}" -o table

Write-Host "`n✅ Done!" -ForegroundColor Green
```

---

### 4️⃣ Get Specific Endpoints for Your Bot
```powershell
# Get Copilot Studio / Bot endpoints
az resource list --resource-type "Microsoft.BotService/botServices" -o table

# Get all URLs and endpoints
az resource list --query "[?type=='Microsoft.Web/sites'].{Name:name, URL:properties.defaultHostName, State:properties.state}" -o table
```

---

### 5️⃣ Get Everything as JSON (for automation)
```powershell
# Export all Azure resources to JSON
az resource list > azure_resources.json

# View the JSON
cat azure_resources.json | ConvertFrom-Json | Format-List
```

---

### 6️⃣ Python Script - Get All Info
```python
# Save this as get_azure_info.py
import subprocess
import json

def run_command(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout

print("🔍 Getting Azure Information...\n")

# Get account info
print("📊 Account Info:")
account = run_command("az account show")
account_data = json.loads(account)
print(f"  Subscription: {account_data['name']}")
print(f"  Subscription ID: {account_data['id']}")
print(f"  Tenant ID: {account_data['tenantId']}\n")

# Get Key Vaults
print("🔐 Key Vaults:")
vaults = run_command("az keyvault list")
vaults_data = json.loads(vaults)
for vault in vaults_data:
    print(f"  • {vault['name']} ({vault['location']})")
print()

# Get Web Apps
print("🌐 Web Apps:")
webapps = run_command("az webapp list")
webapps_data = json.loads(webapps)
for app in webapps_data:
    print(f"  • {app['name']}: https://{app['defaultHostName']}")
print()

# Get all resources
print("📦 All Resources:")
resources = run_command("az resource list")
resources_data = json.loads(resources)
print(f"  Total: {len(resources_data)} resources")
for res in resources_data[:10]:  # First 10
    print(f"  • {res['name']} ({res['type']})")

print("\n✅ Done!")
```

---

## 🚀 Quick Start - Run This Now!

```powershell
# 1. Login to Azure
az login

# 2. Get your subscription ID
az account show --query id -o tsv

# 3. Get ALL Key Vault names
az keyvault list --query "[].name" -o tsv

# 4. Get ALL endpoints
az resource list --query "[?type=='Microsoft.Web/sites'].{Name:name, URL:properties.defaultHostName}" -o table
```

---

## 🔥 Get Your Bot's Endpoint Specifically

```powershell
# Get Copilot Studio URL
az resource list --query "[?contains(name, 'copilot') || contains(name, 'bot')].{Name:name, Type:type, ID:id}" -o table

# Get the exact endpoint
az resource show --ids RESOURCE_ID_FROM_ABOVE --query properties -o json
```

---

## 💡 Pro Tip: Save Everything

```powershell
# Save all info to files
az account show > account_info.json
az keyvault list > vaults.json
az resource list > all_resources.json
az webapp list > webapps.json

# Now you have everything saved!
```

---

## ✅ أسهل طريقة - نسخ والصق!

```powershell
az login && az account show && az keyvault list -o table && az resource list -o table
```

**انسخ هذا الأمر وشغله - بيطلع لك كل شيء! 🎯**
