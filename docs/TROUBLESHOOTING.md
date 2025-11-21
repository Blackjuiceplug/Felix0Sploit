# Troubleshooting Guide

## Common Issues

### "No Internet Connection"
**Solution**: Check your network, firewall settings, or try a different network.

### "API Credentials Not Configured"
**Solution**: Run Option 1 from main menu and enter your API credentials.

### "Invalid Phone Number Format"
**Solution**: Ensure number starts with + and includes country code (e.g., +263712345678).

### "Failed to Send Message"
**Problem**: Message not delivered
**Solutions**:
- Check API credit balance
- Verify sender ID is approved
- Confirm phone number is valid
- Check provider-specific restrictions

### "Module Not Found"
**Solution**: Install dependencies: `pip install -r requirements.txt`

### History File Errors
**Solution**: Delete `sms_history.json` and restart the script.

## Provider-Specific Issues

### D7 Networks
- Ensure Bearer token is valid
- Check originator/sender ID approval

### Twilio
- Verify Account SID and Auth Token
- Check phone number is active

### Africa's Talking
- Confirm username and API key
- Verify sender ID registration

### Nexmo
- Check API key and secret validity
- Ensure sender ID is approved