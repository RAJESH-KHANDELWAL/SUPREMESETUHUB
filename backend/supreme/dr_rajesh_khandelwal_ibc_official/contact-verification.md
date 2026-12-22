# 🔐 CONTACT VERIFICATION SPECIFICATION

## CONTACTS
- **MOBILE:** +91 76119 67229 — PENDING VERIFICATION
- **WHATSAPP:** +91 76119 67229 — PENDING VERIFICATION
- **EMAIL:** DRRAJESHKHANDELWALIBCOFFICIAL@GMAIL.COM — PENDING VERIFICATION
- **TELEGRAM:** +91 76119 67229 — PENDING VERIFICATION (Telegram bot must receive the number through the user's explicit contact-sharing action)

## YOUTAG COMPANY SUPPORT (PUBLIC DETAILS)
- **COMPANY CONTACT PHONE:** +91 96724 27864
- **COMPANY SUPPORT EMAIL:** support@youtagwellness.com
- **OFFICIAL CONTACT PAGE:** https://youtagindia.in/contact.aspx
- These are YouTag company support contacts, not the user's personal mobile/WhatsApp.

## VERIFICATION METHODS
1. **📱 MOBILE:** Send SMS OTP; user enters code to confirm control of the number.
2. **💬 WHATSAPP:** Deliver OTP through an approved WhatsApp Business Platform provider; user enters code. A wa.me link alone is not proof of ownership.
3. **✈️ TELEGRAM:** Use +91 76119 67229 as the intended linked mobile number. The user must explicitly share their Telegram phone contact with the official bot (or complete a supported account-link flow); backend matches it to the pending mobile and validates a one-time link token. A phone number stored in this profile does not itself prove that the Telegram account belongs to the user. See Telegram Bot API contact-sharing documentation: https://core.telegram.org/bots/api#keyboardbutton
4. **📧 EMAIL:** Send a one-time code or single-use verification link to the email address; mark verified only after successful confirmation.

## SECURITY REQUIREMENTS
- OTP / link token expires after 5 minutes.
- Maximum 5 failed attempts per challenge.
- Rate-limit resend and verification requests.
- Generate cryptographically random one-time tokens.
- Store only salted/hashed OTP values or hashed tokens.
- Never log OTPs or include provider API secrets in Git.
- Keep separate timestamps and audit records for each channel.
- Revoke or re-verify when a contact address is changed.

## CURRENT STATUS
**CONFIGURATION AND SPECIFICATION RECORDED.** SMS, WhatsApp Business API, Telegram bot/contact-sharing flow, email delivery provider, backend verification endpoints and live end-to-end tests are not yet connected. Therefore all contact channels remain PENDING, not VERIFIED.
