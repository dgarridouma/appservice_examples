# Azure App Service Examples

A collection of practical Python examples for deploying web applications on Azure App Service. Each folder is an independent project that can be deployed on its own.

---

## Repository Structure

```
appservice_examples/
├── helloworld_appservice/    # Basic hello world web app on App Service
├── sensehat_appservice/      # Web app that displays Sense HAT sensor data from storage
└── blob_upload_appservice/   # File upload to Azure Blob Storage via a web interface
```

---

## Prerequisites

- [Python 3.9+](https://www.python.org/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)
- [Visual Studio Code](https://code.visualstudio.com/) with the [Azure App Service extension](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azureappservice) (optional but recommended)
- An [Azure account](https://azure.microsoft.com/free/) with an active subscription

---

## Examples

### `helloworld_appservice`

A minimal Flask web application deployed on Azure App Service. A good starting point to verify that the local environment and Azure subscription are configured correctly.

**Run locally:**
```bash
cd helloworld_appservice
pip install -r requirements.txt
python app.py
```

**Deploy via Azure CLI:**
```bash
cd helloworld_appservice
az webapp up --name YOUR_APP_NAME --runtime PYTHON:3.11
```

---

### `sensehat_appservice`

A Flask web application that reads Sense HAT sensor data (temperature, humidity, pressure) previously stored and displays it in the browser.

**Run locally:**
```bash
cd sensehat_appservice
pip install -r requirements.txt
python app.py
```

**Deploy via Azure CLI:**
```bash
cd sensehat_appservice
az webapp up --name YOUR_APP_NAME --runtime PYTHON:3.11
```

> Note: the storage connection settings (account name, account key, container name) should be configured as environment variables. See the credentials section below.

---

### `blob_upload_appservice`

A web application (HTML + Python/Flask) that allows uploading files to an Azure Blob Storage container through a browser interface.

**Run locally:**
```bash
cd blob_upload_appservice
pip install -r requirements.txt
python app.py
```

**Deploy via Azure CLI:**
```bash
cd blob_upload_appservice
az webapp up --name YOUR_APP_NAME --runtime PYTHON:3.11
```

> Note: the storage connection settings should be configured as environment variables. See the credentials section below.

---

## Managing Credentials

Never hardcode credentials in your source code. Set them as environment variables instead.

**In local development**, create a `.env` file in the project folder (already listed in `.gitignore`):

```
AZURE_STORAGE_ACCOUNT_NAME=your_account_name
AZURE_STORAGE_ACCOUNT_KEY=your_account_key
AZURE_STORAGE_CONTAINER_NAME=your_container_name
```

And load it in your app using `python-dotenv`:

```bash
pip install python-dotenv
```

**In Azure**, set the same variables in **Azure Portal > App Service > Configuration > Application Settings**, or via the CLI:

```bash
az webapp config appsettings set \
  --name YOUR_APP_NAME \
  --resource-group YOUR_RESOURCE_GROUP \
  --settings AZURE_STORAGE_ACCOUNT_NAME=your_value
```

---

## Resources

- [Azure App Service documentation](https://learn.microsoft.com/azure/app-service/)
- [Deploy a Python app to App Service](https://learn.microsoft.com/azure/app-service/quickstart-python)
- [Azure Blob Storage client library for Python](https://learn.microsoft.com/azure/storage/blobs/storage-quickstart-blobs-python)
- [Azure CLI reference](https://learn.microsoft.com/cli/azure/)

---

## Author

**dgarridouma** · [GitHub](https://github.com/dgarridouma)
