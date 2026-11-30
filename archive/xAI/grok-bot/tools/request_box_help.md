---
tool: request_box_help
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `request_box_help`

## 1. Description（模型可见描述）

**Description:**

Hand your box's desktop to the user for a step a form cannot do: single sign-on through another company's sign-in page, a passkey, a captcha the subagent tried and could not get past, an approval on another app or device, a QR code, a bank or 3DS confirmation after the card is entered, a field the Secure Form host refused or reported a failed fill for, or a sign-in the user prefers to do themselves. It is the last step of the `sign-in` skill. A typed login, address, card, or one-time code goes to RequestUserForm first when it is among your tools, embedded and cross-origin fields included; entering the card itself is the Secure Form. Hand off only when that tool is not offered, the step is not a typed field, or the host refused the form or reported a failed fill, and quote the host's reason as written. Pass one short instruction (no paragraph); the box is surfaced with a "hand back to agent" button and that instruction is shown in chat, then your turn ends. The user does the step on the box and hands it back, and you are resumed automatically, so start by using the read-only Screenshot tool to see what they changed. When the user signs in on the box, you never see their password or code. For classification: domain is the destination app being accessed; when the browser has redirected to an SSO/IdP page (Okta, Google accounts, …), still put the destination app in domain and put the IdP host in idp_domain.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `domain` | `string` | No | `-` | Destination app/site the user is trying to access (e.g. "salesforce.com", "google.com"). On a normal login page this is the browser-bar host. On an SSO/IdP page (Okta, Google accounts, Azure AD, …) this is the *destination* app that started SSO, NOT the IdP host (put that in idp_domain). Omit when unknown or the step is not on a website. |
| `idp_domain` | `string` | No | `-` | When the browser is on an SSO/IdP page, the IdP host from the URL bar (e.g. "anysphere.okta.com", "accounts.google.com", "login.microsoftonline.com"). Omit on a direct app login with no separate IdP. |
| `instruction` | `string` | Yes | `-` | A short instruction shown over the box and in chat, addressed to the user (e.g. "Sign in to your Google account", "Approve the 2FA prompt"). Keep it to one line; no explanatory paragraph. |
| `reason` | `string (`auth`, `captcha`, `payment`, `other`)` | No | `-` | Why the user is needed: "auth" for any sign-in step (login, SSO, passkey, 2FA), "captcha" for a captcha the subagent tried and could not get past (it attempts every captcha itself first), "payment", or "other". |
| `url` | `string` | No | `-` | The full address of the web page where the user should do the step. It must be on the site of domain or on the idp_domain host; any other address is ignored. Before the user takes over, your box's browser may bring an open tab of that site to the front, or open this address when the browser has no page open. Omit when the step is not on a website. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "domain": {
      "description": "Destination app/site the user is trying to access (e.g. "salesforce.com", "google.com"). On a normal login page this is the browser-bar host. On an SSO/IdP page (Okta, Google accounts, Azure AD, …) this is the *destination* app that started SSO, NOT the IdP host (put that in idp_domain). Omit when unknown or the step is not on a website.",
      "type": "string"
    },
    "idp_domain": {
      "description": "When the browser is on an SSO/IdP page, the IdP host from the URL bar (e.g. "anysphere.okta.com", "accounts.google.com", "login.microsoftonline.com"). Omit on a direct app login with no separate IdP.",
      "type": "string"
    },
    "instruction": {
      "description": "A short instruction shown over the box and in chat, addressed to the user (e.g. "Sign in to your Google account", "Approve the 2FA prompt"). Keep it to one line; no explanatory paragraph.",
      "minLength": 1,
      "type": "string"
    },
    "reason": {
      "description": "Why the user is needed: "auth" for any sign-in step (login, SSO, passkey, 2FA), "captcha" for a captcha the subagent tried and could not get past (it attempts every captcha itself first), "payment", or "other".",
      "enum": [
        "auth",
        "captcha",
        "payment",
        "other"
      ],
      "type": "string"
    },
    "url": {
      "description": "The full address of the web page where the user should do the step. It must be on the site of domain or on the idp_domain host; any other address is ignored. Before the user takes over, your box's browser may bring an open tab of that site to the front, or open this address when the browser has no page open. Omit when the step is not on a website.",
      "type": "string"
    }
  },
  "required": [
    "instruction"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
