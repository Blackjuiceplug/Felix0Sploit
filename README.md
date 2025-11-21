# FelixSploit SMS Broadcast Tool

![Version](https://img.shields.io/badge/version-1.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.6+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

**Professional SMS Gateway Tool** by **BlackjuicePlug**

A powerful, multi-provider SMS broadcasting tool that supports single and bulk message sending through multiple legitimate SMS gateway providers.

![FelixSploit Screenshot](Screenshot.png)

---

## 🚀 Features

- ✅ **Multi-Provider Support**: D7 Networks, Twilio, Africa's Talking, Nexmo (Vonage)
- ✅ **Single SMS Sending**: Send to one recipient at a time
- ✅ **Broadcast Mode**: Send to multiple recipients simultaneously
- ✅ **Secure Configuration**: API credentials stored locally in JSON format
- ✅ **Batch Processing**: Efficient bulk sending with rate limiting
- ✅ **Colorful UI**: Beautiful terminal interface with color-coded outputs
- ✅ **Error Handling**: Comprehensive error detection and reporting
- ✅ **Cross-Platform**: Works on Windows and Linux

---

## 📋 Prerequisites

- Python 3.6 or higher
- Internet connection
- Valid API credentials from at least one SMS provider

---

## 🔧 Installation

### 1. Clone or Download
```bash
git clone https://github.com/yourusername/felixsploit-sms.git
cd felixsploit-sms
```

### 2. Install Dependencies

**Using requirements.txt (Recommended)**:
```bash
pip install -r requirements.txt
```

**Manual Installation**:
```bash
pip install requests termcolor colorama pystyle
```

The script will also automatically install missing packages on first run.

### 3. Run the Tool
```bash
python felixsploit.py
```

---

## ⚙️ Configuration

### First-Time Setup

1. Run the script and select **Option 1: Configure API Credentials**
2. Choose your SMS provider
3. Enter your API credentials:

#### D7 Networks
- **API Token**: Your D7 Bearer token
- **Originator**: Your sender ID (e.g., "YourBrand")

#### Twilio
- **Account SID**: From Twilio console
- **Auth Token**: From Twilio console
- **From Number**: Your Twilio phone number (e.g., +1234567890)

#### Africa's Talking
- **Username**: Your Africa's Talking username
- **API Key**: Your API key
- **Sender ID**: Your approved sender ID

#### Nexmo (Vonage)
- **API Key**: Your Nexmo API key
- **API Secret**: Your Nexmo API secret
- **From**: Your sender name or number

### Configuration File

Credentials are stored in `sms_config.json`:
```json
{
    "d7": {
        "api_token": "your_token_here",
        "originator": "YourBrand"
    },
    "twilio": {
        "account_sid": "",
        "auth_token": "",
        "from_number": ""
    },
    ...
}
```

---

## 📱 Usage

### Menu Options

```
1. Configure API Credentials - Set up your provider keys
2. Send Single SMS          - Send to one number
3. Send Broadcast SMS       - Send to multiple numbers
4. Usage Guide              - View instructions
5. Exit                     - Close the program
```

### Send Single SMS

1. Select **Option 2**
2. Choose your SMS provider (1-4)
3. Enter recipient phone number with country code: `+263812345678`
4. Type your message
5. Press Enter to send

### Send Broadcast SMS

1. Select **Option 3**
2. Choose your SMS provider (1-4)
3. Enter multiple numbers separated by commas:
   ```
   +263812345678,+263987654321,+263811223344
   ```
4. Type your message
5. Press Enter to send to all recipients

---

## 📞 Phone Number Format

**IMPORTANT**: Always include the country code with `+` prefix

✅ **Correct Format**:
- `+263812345678` (Zimbabwe)
- `+1234567890` (USA)
- `+447123456789` (UK)
- `+254712345678` (Kenya)

❌ **Incorrect Format**:
- `0812345678` (Missing country code)
- `263812345678` (Missing + prefix)
- `+263 81 234 5678` (Contains spaces)

---

## 🌍 Supported Providers

### D7 Networks
- **Coverage**: Global
- **Features**: Batch sending, delivery reports
- **Best For**: High-volume international SMS
- **Website**: [https://d7networks.com](https://d7networks.com)

### Twilio
- **Coverage**: 180+ countries
- **Features**: Programmable SMS, MMS support
- **Best For**: Enterprise solutions
- **Website**: [https://twilio.com](https://twilio.com)

### Africa's Talking
- **Coverage**: African markets
- **Features**: Optimized for Africa, USSD support
- **Best For**: African businesses
- **Website**: [https://africastalking.com](https://africastalking.com)

### Nexmo (Vonage)
- **Coverage**: Global
- **Features**: SMS, Voice, Video APIs
- **Best For**: Multi-channel communications
- **Website**: [https://vonage.com](https://vonage.com)

---

## 🔒 Security Best Practices

1. **Never share your `sms_config.json` file**
2. **Keep API credentials confidential**
3. **Use environment variables for production**
4. **Regularly rotate your API keys**
5. **Monitor your API usage and costs**
6. **Add `sms_config.json` to `.gitignore`**

---

## ⚠️ Legal & Compliance

### Important Notes

- ✅ **Only use this tool for legitimate purposes**
- ✅ **Obtain consent before sending marketing messages**
- ✅ **Comply with local telecommunications regulations**
- ✅ **Follow GDPR, TCPA, and anti-spam laws**
- ✅ **Respect opt-out requests immediately**
- ❌ **Do NOT use for spam or unsolicited messages**
- ❌ **Do NOT send messages without recipient consent**

### Regulations by Region

- **USA**: TCPA (Telephone Consumer Protection Act)
- **Europe**: GDPR, ePrivacy Directive
- **Africa**: Various national telecommunications acts
- **Global**: Respect local laws and carrier guidelines

---

## 🐛 Troubleshooting

### "No Internet Connection"
- Check your network connection
- Verify firewall settings
- Try a different network

### "API Credentials Not Configured"
- Run Option 1 to configure credentials
- Verify credentials are correct
- Check `sms_config.json` exists

### "Failed to Send Message"
- Verify phone number format includes country code
- Check API credit balance
- Ensure sender ID is approved
- Review provider-specific restrictions

### "Invalid Provider Selection"
- Choose a number between 1-4
- Ensure provider is properly configured

---

## 📊 Rate Limits

Be aware of provider rate limits:

- **D7 Networks**: Check your plan limits
- **Twilio**: 1 message/second (default)
- **Africa's Talking**: Varies by account type
- **Nexmo**: 20-30 messages/second

The tool includes automatic delays to prevent rate limit issues.

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👨‍💻 Author

**BlackjuicePlug**

- Tool: FelixSploit SMS Broadcast Tool
- Version: 1.0
- Year: 2024

---

## 🙏 Acknowledgments

- D7 Networks for reliable SMS API
- Twilio for comprehensive documentation
- Africa's Talking for African market focus
- Nexmo/Vonage for global coverage
- Python community for excellent libraries

---

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review provider documentation
3. Open an issue on GitHub

---

## ⚡ Quick Start Example

```bash
# 1. Run the tool
python felixsploit.py

# 2. Configure D7 Networks (Option 1)
Choose Provider: 1
Enter API Token: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Enter Originator: YourBrand

# 3. Send a test message (Option 2)
Choose Provider: 1
Phone Number: +263812345678
Message: Hello from FelixSploit!

# 4. Success!
[✔] Message sent successfully to +263812345678
```

---

## 🔄 Updates

### Version 1.0 (Current)
- Initial release
- Multi-provider support
- Single and broadcast modes
- Secure configuration management
- Colorful terminal UI

---

**Remember**: Use this tool responsibly and ethically. Always obtain proper consent before sending messages.

**Happy Broadcasting! 📱✨**