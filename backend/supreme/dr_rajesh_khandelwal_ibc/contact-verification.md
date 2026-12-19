# 🔐 CONTACT VERIFICATION SPECIFICATION

## CONTACTS
- **MOBILE:** +91 76119 67229 — PENDING VERIFICATION
- **WHATSAPP:** +91 76119 67229 — PENDING VERIFICATION
- **EMAIL:** DRRAJESHKHANDELWALIBC@GMAIL.COM — PENDING VERIFICATION
- **TELEGRAM:** USERNAME NOT CONFIGURED — PENDING

## YOUTAG COMPANY SUPPORT (PUBLIC DETAILS)
- **COMPANY CONTACT PHONE:** +91 96724 27864
- **COMPANY SUPPORT EMAIL:** support@youtagwellness.com
- **OFFICIAL CONTACT PAGE:** https://youtagindia.in/contact.aspx
- These are YouTag company support contacts, not the user's personal mobile/WhatsApp.

## VERIFICATION METHODS
1. **📱 MOBILE:** Send SMS OTP; user enters code to confirm control of the number.
2. **💬 WHATSAPP:** Deliver OTP through an approved WhatsApp Business Platform provider; user enters code. A wa.me link alone is not proof of ownership.
3. **✈️ TELEGRAM:** User opens the official bot deep link and presses Start; backend validates the one-time link token and Telegram user/chat identity. Telegram bots cannot initiate a conversation until the user starts or messages the bot. See Telegram's official bot documentation: https://core.telegram.org/bots/features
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
**CONFIGURATION AND SPECIFICATION RECORDED.** SMS, WhatsApp Business API, Telegram bot, email delivery provider, backend verification endpoints and live end-to-end tests are not yet connected. Therefore all contact channels remain PENDING, not VERIFIED.
