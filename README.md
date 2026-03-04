# 📡 Hotspot Bypass - Header Modifier Proxy

An HTTP proxy tool that modifies request headers to bypass mobile hotspot/tethering detection by carriers.

---

## ⚠️ DISCLAIMER

> **This software is provided strictly for educational and research purposes only.**
>
> This tool was developed to learn about network security, HTTP protocols, and proxy servers.
>
> - By using this tool, you may be **violating your mobile carrier's terms of service**.
> - Unauthorized use may result in **legal consequences** or **service termination**.
> - The developer assumes **no responsibility** for any misuse of this tool.
> - The user assumes **all risk and liability** associated with its use.
> - This tool is **not intended** to encourage or facilitate any illegal activity.
>
> **Please review your local laws and carrier agreements before using this tool.**

---

## 🔧 How It Works

This tool uses the [mitmproxy](https://mitmproxy.org/) library to create a local HTTP proxy server that performs the following modifications:

| Action | Description |
|--------|-------------|
| **User-Agent Spoofing** | Replaces the desktop browser User-Agent with a mobile device signature (Android Chrome) |
| **X-Forwarded-For Removal** | Strips this header which can reveal tethering usage |
| **Via Header Removal** | Removes this header which can indicate proxy/tethering activity |

---

## 📋 Requirements

- Python 3.8+
- mitmproxy

```bash
pip install mitmproxy
```

---

## 🚀 Usage

### 1. Start the Proxy

```bash
python header_modifier_proxy.py
```

The proxy will start listening on `127.0.0.1:8089`.

### 2. Configure Windows Proxy Settings

1. Go to **Settings** → **Network & Internet** → **Proxy**
2. Under **Manual proxy setup**, toggle **"Use a proxy server"** to **On**
3. Enter the following:
   - **Address:** `127.0.0.1`
   - **Port:** `8089`
4. Click **Save**

### 3. Stop the Proxy

1. Press `Ctrl+C` in the terminal to stop the proxy
2. Disable **"Use a proxy server"** in Windows proxy settings

---

## 📁 File Structure

```
hotspot bypass/
├── header_modifier_proxy.py   # Main proxy script
└── README.md                  # This file
```

---

## ⚡ Limitations

- Only modifies **HTTP headers** — does not handle all detection methods
- Does **not** bypass **TTL (Time To Live)** based detection
- Does **not** bypass **DPI (Deep Packet Inspection)** based detection
- Does **not** bypass **DNS query** based detection
- You may receive certificate warnings for HTTPS traffic

---

## 📄 License

This project is for educational purposes only. It is not distributed under any license.
