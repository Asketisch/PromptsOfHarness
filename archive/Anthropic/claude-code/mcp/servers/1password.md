# MCP Server: `1password`

#### `mcp__1password__authenticate`

Authenticate with the 1Password desktop app to access 1Password Environment tools.  
```json
{
  "type": "object",
  "properties": {}
}
```

#### `mcp__1password__list_environments`

List all 1Password Environments in a specified account.  
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "accountId": {
      "description": "The ID of the account to list Environments for",
      "type": "string"
    }
  },
  "required": [
    "accountId"
  ]
}
```

#### `mcp__1password__list_variables`

Retrieve a list of environment variable names stored in a 1Password Environment.  
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "accountId": {
      "description": "The ID of the account the Environment belongs to",
      "type": "string"
    },
    "environmentId": {
      "description": "The ID of the Environment to list variables for",
      "type": "string"
    }
  },
  "required": [
    "accountId",
    "environmentId"
  ]
}
```

#### `mcp__1password__append_variables`

Add environment variables to a 1Password Environment.  
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "$defs": {
    "VariableInput": {
      "description": "A single environment variable to set.",
      "type": "object",
      "properties": {
        "name": {
          "description": "The name of the environment variable (e.g. ACME_API_KEY)",
          "type": "string"
        },
        "value": {
          "description": "The value of the environment variable",
          "type": "string"
        },
        "concealed": {
          "description": "Whether the value should be concealed when displayed",
          "type": "boolean"
        }
      },
      "required": [
        "name",
        "value",
        "concealed"
      ]
    }
  },
  "properties": {
    "accountId": {
      "description": "The ID of the account the Environment belongs to",
      "type": "string"
    },
    "environmentId": {
      "description": "The ID of the Environment to update variables in",
      "type": "string"
    },
    "variables": {
      "description": "The variables to add to the Environment",
      "items": {
        "$ref": "#/$defs/VariableInput"
      },
      "type": "array"
    }
  },
  "required": [
    "accountId",
    "environmentId",
    "variables"
  ]
}
```

#### `mcp__1password__create_environment`

Create a new 1Password Environment in a specified account.  
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "accountId": {
      "description": "The ID of the account to create the Environment in",
      "type": "string"
    },
    "environmentName": {
      "description": "The name for the new Environment",
      "type": "string"
    }
  },
  "required": [
    "accountId",
    "environmentName"
  ]
}
```

#### `mcp__1password__rename_environment`

Rename a 1Password Environment in a specified account.  
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "accountId": {
      "description": "The ID of the account the Environment belongs to",
      "type": "string"
    },
    "environmentId": {
      "description": "The ID of the Environment to rename",
      "type": "string"
    },
    "environmentName": {
      "description": "The new name for the Environment",
      "type": "string"
    }
  },
  "required": [
    "accountId",
    "environmentId",
    "environmentName"
  ]
}
```

#### `mcp__1password__create_local_env_file`

Create a locally mounted .env file for a 1Password Environment.  
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "accountId": {
      "description": "The ID of the account the Environment belongs to",
      "type": "string"
    },
    "environmentId": {
      "description": "The ID of the Environment to create the local .env file in",
      "type": "string"
    },
    "environmentName": {
      "description": "The name of the Environment",
      "type": "string"
    },
    "mountPath": {
      "description": "The file system path where the .env file should be mounted",
      "type": "string"
    }
  },
  "required": [
    "accountId",
    "environmentId",
    "environmentName",
    "mountPath"
  ]
}
```

#### `mcp__1password__list_local_env_files`

List all locally mounted .env files from a 1Password Environment.  
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "accountId": {
      "description": "The ID of the account the Environment belongs to",
      "type": "string"
    },
    "environmentId": {
      "description": "The ID of the Environment to list local .env files for",
      "type": "string"
    }
  },
  "required": [
    "accountId",
    "environmentId"
  ]
}
```
