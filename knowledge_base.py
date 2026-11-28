"""
Knowledge Base Module for AI Help Desk Assistant

This module contains the IT support knowledge base with categorized
solutions for common technical issues. It uses keyword matching and
relevance scoring to find the best response for user queries.
"""

import re
from difflib import SequenceMatcher


# Comprehensive IT support knowledge base organized by category
KNOWLEDGE_BASE = {
    "password": {
        "title": "Password & Account Issues",
        "icon": "🔑",
        "entries": [
            {
                "keywords": ["reset password", "forgot password", "change password",
                             "password expired", "can't login", "cant login",
                             "locked out", "account locked"],
                "question": "How do I reset my password?",
                "answer": (
                    "To reset your password, follow these steps:\n\n"
                    "1. Go to the login page and click 'Forgot Password'\n"
                    "2. Enter your registered email address\n"
                    "3. Check your inbox for a password reset link (check spam folder too)\n"
                    "4. Click the link and create a new password\n"
                    "5. Your new password must be at least 8 characters with a mix of "
                    "uppercase, lowercase, numbers, and special characters\n\n"
                    "If you're still locked out after 30 minutes, contact IT support "
                    "directly at ext. 4357."
                ),
                "severity": "medium"
            },
            {
                "keywords": ["two factor", "2fa", "mfa", "multi factor",
                             "authenticator", "verification code"],
                "question": "How do I set up two-factor authentication (2FA)?",
                "answer": (
                    "To set up two-factor authentication:\n\n"
                    "1. Log into your account and go to Security Settings\n"
                    "2. Click 'Enable Two-Factor Authentication'\n"
                    "3. Choose your preferred method:\n"
                    "   - Authenticator App (recommended): Download Google Authenticator "
                    "or Microsoft Authenticator\n"
                    "   - SMS: Receive codes via text message\n"
                    "4. Scan the QR code with your authenticator app or enter your "
                    "phone number\n"
                    "5. Enter the verification code to confirm setup\n"
                    "6. Save your backup recovery codes in a secure location\n\n"
                    "2FA adds an extra layer of security to your account."
                ),
                "severity": "low"
            },
            {
                "keywords": ["unlock account", "too many attempts",
                             "account disabled", "account suspended"],
                "question": "My account is locked after too many failed attempts",
                "answer": (
                    "Your account automatically locks after 5 failed login attempts "
                    "as a security measure.\n\n"
                    "To unlock your account:\n"
                    "1. Wait 30 minutes for the automatic unlock\n"
                    "2. Or use the 'Forgot Password' link to reset immediately\n"
                    "3. If neither works, contact IT support with your employee ID\n\n"
                    "To prevent future lockouts:\n"
                    "- Use a password manager to store your credentials\n"
                    "- Make sure Caps Lock is off when typing your password\n"
                    "- Clear your browser's saved passwords if they're outdated"
                ),
                "severity": "medium"
            }
        ]
    },
    "network": {
        "title": "Network & Connectivity",
        "icon": "🌐",
        "entries": [
            {
                "keywords": ["wifi", "wi-fi", "wireless", "can't connect",
                             "no internet", "internet down", "network",
                             "connection", "disconnected", "slow internet"],
                "question": "I can't connect to the WiFi / Internet is not working",
                "answer": (
                    "Try these troubleshooting steps:\n\n"
                    "1. Toggle WiFi off and on in your device settings\n"
                    "2. Forget the network and reconnect:\n"
                    "   - Go to WiFi settings → Select the network → Forget\n"
                    "   - Reconnect using your credentials\n"
                    "3. Restart your device\n"
                    "4. Check if other devices can connect (to rule out a "
                    "device-specific issue)\n"
                    "5. Move closer to the WiFi access point\n"
                    "6. Try connecting to a different network (e.g., Guest WiFi)\n\n"
                    "If the issue persists:\n"
                    "- Run network diagnostics (Windows: right-click WiFi icon → "
                    "Troubleshoot; Mac: Wireless Diagnostics)\n"
                    "- Check if a VPN is interfering with your connection\n"
                    "- Contact IT if the entire office is affected"
                ),
                "severity": "high"
            },
            {
                "keywords": ["vpn", "remote access", "work from home",
                             "connect remotely", "virtual private network"],
                "question": "How do I connect to the VPN?",
                "answer": (
                    "To connect to the company VPN:\n\n"
                    "1. Download the VPN client from the IT portal "
                    "(if not already installed)\n"
                    "2. Open the VPN application\n"
                    "3. Enter the server address: vpn.company.com\n"
                    "4. Log in with your company credentials\n"
                    "5. Complete the 2FA verification if prompted\n"
                    "6. Wait for the connection to establish (green icon = connected)\n\n"
                    "Common VPN issues:\n"
                    "- 'Connection timed out': Check your internet connection first\n"
                    "- 'Authentication failed': Verify your password hasn't expired\n"
                    "- Slow performance: Try a different VPN server location\n"
                    "- Disconnects frequently: Update the VPN client to the latest version"
                ),
                "severity": "medium"
            },
            {
                "keywords": ["slow network", "bandwidth", "speed",
                             "lag", "latency", "buffering"],
                "question": "My network connection is very slow",
                "answer": (
                    "To improve your network speed:\n\n"
                    "1. Run a speed test at speedtest.net to check your current speed\n"
                    "2. Close unnecessary browser tabs and applications\n"
                    "3. Disconnect other devices from the same network\n"
                    "4. If on WiFi, try connecting via ethernet cable\n"
                    "5. Clear your browser cache and cookies\n"
                    "6. Restart your router/modem (unplug for 30 seconds)\n"
                    "7. Check for large downloads or updates running in the background\n\n"
                    "If speeds are consistently below expected:\n"
                    "- Contact IT to check for network congestion\n"
                    "- Request a network diagnostic scan\n"
                    "- Your IT team may need to check the access point near you"
                ),
                "severity": "medium"
            }
        ]
    },
    "email": {
        "title": "Email & Communication",
        "icon": "📧",
        "entries": [
            {
                "keywords": ["email not working", "can't send email",
                             "email down", "outlook", "email error",
                             "can't receive email", "inbox full"],
                "question": "My email is not working / I can't send or receive emails",
                "answer": (
                    "Troubleshooting email issues:\n\n"
                    "1. Check your internet connection first\n"
                    "2. Try accessing email through the web portal (outlook.office.com)\n"
                    "3. If using Outlook desktop:\n"
                    "   - Check if Outlook shows 'Disconnected' in the status bar\n"
                    "   - Go to File → Account Settings → Repair Account\n"
                    "   - Clear the Outlook cache: Close Outlook → Delete OST file → "
                    "Reopen\n"
                    "4. Check your mailbox size (quota may be exceeded)\n"
                    "5. Verify your password hasn't expired\n\n"
                    "For specific errors:\n"
                    "- 'Mailbox full': Archive or delete old emails\n"
                    "- 'Certificate error': Update Outlook to the latest version\n"
                    "- 'Server not found': Check email server settings with IT"
                ),
                "severity": "high"
            },
            {
                "keywords": ["spam", "phishing", "suspicious email",
                             "scam", "malicious email", "junk"],
                "question": "I received a suspicious/phishing email",
                "answer": (
                    "If you receive a suspicious email:\n\n"
                    "⚠️ DO NOT:\n"
                    "- Click any links in the email\n"
                    "- Download any attachments\n"
                    "- Reply to the sender\n"
                    "- Forward it to other employees\n\n"
                    "✅ DO:\n"
                    "1. Report it using the 'Report Phishing' button in Outlook\n"
                    "2. Or forward it to security@company.com\n"
                    "3. Delete the email from your inbox\n"
                    "4. If you already clicked a link or entered credentials:\n"
                    "   - Change your password immediately\n"
                    "   - Contact IT Security right away\n"
                    "   - Run a full antivirus scan\n\n"
                    "Signs of phishing: urgent language, misspelled sender domain, "
                    "requests for personal info, unexpected attachments."
                ),
                "severity": "high"
            },
            {
                "keywords": ["calendar", "meeting invite", "teams meeting",
                             "zoom", "schedule meeting"],
                "question": "How do I schedule a meeting or set up a video call?",
                "answer": (
                    "To schedule a meeting:\n\n"
                    "In Outlook:\n"
                    "1. Open Calendar → Click 'New Meeting'\n"
                    "2. Add attendees, subject, and time\n"
                    "3. Click 'Teams Meeting' to add a video link automatically\n"
                    "4. Click 'Send'\n\n"
                    "In Microsoft Teams:\n"
                    "1. Go to Calendar → 'New Meeting'\n"
                    "2. Fill in details and add participants\n"
                    "3. A Teams link is automatically included\n\n"
                    "Tips:\n"
                    "- Check attendees' availability using the Scheduling Assistant\n"
                    "- Set reminders for important meetings\n"
                    "- Include an agenda in the meeting description\n"
                    "- For recurring meetings, use the 'Recurrence' option"
                ),
                "severity": "low"
            }
        ]
    },
    "software": {
        "title": "Software & Applications",
        "icon": "💻",
        "entries": [
            {
                "keywords": ["install software", "download program",
                             "new application", "software request",
                             "need program", "install app"],
                "question": "How do I request or install new software?",
                "answer": (
                    "To request new software:\n\n"
                    "1. Check the Company Software Center first:\n"
                    "   - Windows: Start Menu → Company Software Center\n"
                    "   - Mac: Self Service application\n"
                    "2. If the software isn't available there:\n"
                    "   - Submit a Software Request ticket through the IT portal\n"
                    "   - Include: software name, version, business justification\n"
                    "   - Manager approval may be required\n"
                    "3. IT will review for licensing and security compliance\n"
                    "4. Approved software will be deployed to your machine\n\n"
                    "⚠️ Do NOT install software from the internet without IT approval. "
                    "Unauthorized software may violate security policies."
                ),
                "severity": "low"
            },
            {
                "keywords": ["update", "upgrade", "windows update",
                             "patch", "software update", "system update"],
                "question": "How do I update my software / operating system?",
                "answer": (
                    "For system updates:\n\n"
                    "Windows:\n"
                    "1. Go to Settings → Update & Security → Windows Update\n"
                    "2. Click 'Check for updates'\n"
                    "3. Install available updates and restart when prompted\n\n"
                    "Mac:\n"
                    "1. Go to System Settings → General → Software Update\n"
                    "2. Click 'Update Now' if updates are available\n\n"
                    "For application updates:\n"
                    "- Most company apps update automatically via the Software Center\n"
                    "- For manual updates, check the app's Help → Check for Updates\n\n"
                    "Best practices:\n"
                    "- Save your work before installing updates\n"
                    "- Don't postpone critical security updates\n"
                    "- Restart your computer at least once a week"
                ),
                "severity": "low"
            },
            {
                "keywords": ["crash", "frozen", "not responding",
                             "app crash", "blue screen", "bsod",
                             "freeze", "hung", "stuck"],
                "question": "My application/computer keeps crashing or freezing",
                "answer": (
                    "If an application is frozen:\n\n"
                    "1. Wait 1-2 minutes — it may recover on its own\n"
                    "2. Try pressing Ctrl+Alt+Delete (Windows) or "
                    "Cmd+Option+Esc (Mac)\n"
                    "3. Select the frozen application → Click 'End Task' / "
                    "'Force Quit'\n"
                    "4. Reopen the application\n\n"
                    "If your entire computer is frozen:\n"
                    "1. Hold the power button for 10 seconds to force shutdown\n"
                    "2. Wait 30 seconds, then turn it back on\n"
                    "3. If the problem recurs, boot in Safe Mode\n\n"
                    "Preventive measures:\n"
                    "- Keep your system updated\n"
                    "- Close unused applications to free up memory\n"
                    "- Check available disk space (keep at least 10% free)\n"
                    "- Run disk cleanup regularly\n"
                    "- If crashes persist, contact IT for a diagnostic check"
                ),
                "severity": "high"
            }
        ]
    },
    "hardware": {
        "title": "Hardware & Devices",
        "icon": "🖥️",
        "entries": [
            {
                "keywords": ["printer", "print", "can't print",
                             "printer offline", "printing", "paper jam"],
                "question": "I can't print / Printer is not working",
                "answer": (
                    "Printer troubleshooting steps:\n\n"
                    "1. Check if the printer is powered on and online\n"
                    "2. Verify the printer has paper and ink/toner\n"
                    "3. Check for paper jams (open all trays and covers)\n"
                    "4. On your computer:\n"
                    "   - Go to Settings → Printers & Scanners\n"
                    "   - Right-click the printer → 'Set as default'\n"
                    "   - Try 'Troubleshoot' option\n"
                    "5. Clear the print queue:\n"
                    "   - Open print queue → Cancel all documents\n"
                    "   - Restart the Print Spooler service\n"
                    "6. Remove and re-add the printer\n\n"
                    "If the printer shows 'Offline':\n"
                    "- Check the USB/network cable connection\n"
                    "- Restart both the printer and your computer\n"
                    "- Ensure you're on the same network as the printer"
                ),
                "severity": "medium"
            },
            {
                "keywords": ["monitor", "display", "screen", "second monitor",
                             "dual monitor", "external display", "hdmi",
                             "no display", "blank screen"],
                "question": "My monitor/display is not working",
                "answer": (
                    "Display troubleshooting:\n\n"
                    "1. Check all cable connections (HDMI, DisplayPort, USB-C)\n"
                    "2. Make sure the monitor is powered on\n"
                    "3. Try a different cable or port\n"
                    "4. For external monitors:\n"
                    "   - Windows: Press Win+P → Select display mode\n"
                    "   - Mac: System Settings → Displays → Detect Displays\n"
                    "5. Update your display drivers:\n"
                    "   - Windows: Device Manager → Display Adapters → Update Driver\n\n"
                    "For dual monitor setup:\n"
                    "1. Connect the second monitor\n"
                    "2. Right-click desktop → Display Settings\n"
                    "3. Click 'Detect' if the monitor isn't shown\n"
                    "4. Choose 'Extend' or 'Duplicate' display mode\n"
                    "5. Arrange monitors to match physical placement"
                ),
                "severity": "medium"
            },
            {
                "keywords": ["keyboard", "mouse", "trackpad", "touchpad",
                             "bluetooth", "usb device", "peripheral",
                             "headset", "webcam", "microphone"],
                "question": "My keyboard/mouse/peripheral device is not working",
                "answer": (
                    "For wired devices:\n"
                    "1. Unplug and replug the USB cable\n"
                    "2. Try a different USB port\n"
                    "3. Test with a different device to rule out port issues\n"
                    "4. Check Device Manager for driver issues (yellow warning icon)\n\n"
                    "For wireless/Bluetooth devices:\n"
                    "1. Check battery level — replace batteries or charge the device\n"
                    "2. Turn Bluetooth off and on again\n"
                    "3. Remove the device from Bluetooth settings and re-pair:\n"
                    "   - Settings → Bluetooth → Remove device → Add device\n"
                    "4. Make sure the device is in pairing mode\n"
                    "5. Check if the USB receiver (dongle) is properly connected\n\n"
                    "For webcam/microphone issues:\n"
                    "- Check app permissions: Settings → Privacy → Camera/Microphone\n"
                    "- Select the correct device in your video conferencing app\n"
                    "- Update drivers if needed"
                ),
                "severity": "low"
            }
        ]
    },
    "security": {
        "title": "Security & Data Protection",
        "icon": "🔒",
        "entries": [
            {
                "keywords": ["virus", "malware", "antivirus", "infected",
                             "ransomware", "trojan", "spyware", "threat"],
                "question": "I think my computer has a virus/malware",
                "answer": (
                    "If you suspect malware infection:\n\n"
                    "⚠️ IMMEDIATE STEPS:\n"
                    "1. Disconnect from the network (unplug ethernet/disable WiFi)\n"
                    "2. Do NOT turn off your computer\n"
                    "3. Contact IT Security immediately\n"
                    "4. Note any unusual behavior you've observed\n\n"
                    "While waiting for IT:\n"
                    "- Don't open any new files or applications\n"
                    "- Don't connect USB drives or external devices\n"
                    "- Don't try to 'fix' it yourself\n\n"
                    "Signs of infection:\n"
                    "- Unexpected pop-ups or ads\n"
                    "- Computer running unusually slow\n"
                    "- Programs opening/closing on their own\n"
                    "- Files encrypted or missing\n"
                    "- Unusual network activity\n"
                    "- Browser homepage changed without your action"
                ),
                "severity": "critical"
            },
            {
                "keywords": ["data backup", "backup", "restore files",
                             "lost files", "recover data", "deleted files"],
                "question": "How do I back up my data or recover lost files?",
                "answer": (
                    "Data backup options:\n\n"
                    "Company cloud storage:\n"
                    "- Save important files to OneDrive/SharePoint\n"
                    "- Files sync automatically when you're online\n"
                    "- Access from any device with your company login\n\n"
                    "To recover deleted files:\n"
                    "1. Check the Recycle Bin (Windows) or Trash (Mac)\n"
                    "2. Check OneDrive's 'Recycle Bin' for cloud files\n"
                    "3. Right-click the folder → 'Restore previous versions'\n"
                    "4. Contact IT for backup restoration if needed\n\n"
                    "Best practices:\n"
                    "- Save work to cloud storage, not just your desktop\n"
                    "- Enable AutoSave in Office applications\n"
                    "- Don't store sensitive data on USB drives\n"
                    "- Regularly clean up unnecessary files"
                ),
                "severity": "medium"
            }
        ]
    }
}


def calculate_relevance_score(query, keywords):
    """
    Calculate how relevant a knowledge base entry is to a user's query.

    Uses a combination of exact keyword matching and fuzzy string matching
    to determine relevance. Returns a score from 0 to 1.

    Args:
        query (str): The user's search query (lowercase).
        keywords (list): List of keywords for a knowledge base entry.

    Returns:
        float: Relevance score between 0 and 1.
    """
    query_lower = query.lower()
    query_words = set(re.findall(r'\w+', query_lower))
    max_score = 0

    for keyword in keywords:
        keyword_lower = keyword.lower()
        keyword_words = set(re.findall(r'\w+', keyword_lower))

        # Exact phrase match gets highest score
        if keyword_lower in query_lower:
            max_score = max(max_score, 1.0)
            continue

        # Word overlap scoring
        common_words = query_words & keyword_words
        if common_words:
            overlap_score = len(common_words) / max(len(keyword_words), 1)
            max_score = max(max_score, overlap_score * 0.8)

        # Fuzzy matching for typos and variations
        similarity = SequenceMatcher(None, query_lower, keyword_lower).ratio()
        if similarity > 0.6:
            max_score = max(max_score, similarity * 0.7)

    return max_score


def search_knowledge_base(query, threshold=0.3):
    """
    Search the knowledge base for entries matching the user's query.

    Args:
        query (str): The user's search query.
        threshold (float): Minimum relevance score to include a result.

    Returns:
        list: Sorted list of matching entries with their scores.
    """
    results = []

    for category_key, category in KNOWLEDGE_BASE.items():
        for entry in category["entries"]:
            score = calculate_relevance_score(query, entry["keywords"])
            if score >= threshold:
                results.append({
                    "category": category["title"],
                    "category_key": category_key,
                    "icon": category["icon"],
                    "question": entry["question"],
                    "answer": entry["answer"],
                    "severity": entry["severity"],
                    "score": score
                })

    # Sort by relevance score (highest first)
    results.sort(key=lambda x: x["score"], reverse=True)
    return results


def get_all_categories():
    """
    Return all categories with their titles and icons.

    Returns:
        list: List of category dictionaries.
    """
    categories = []
    for key, category in KNOWLEDGE_BASE.items():
        categories.append({
            "key": key,
            "title": category["title"],
            "icon": category["icon"],
            "count": len(category["entries"])
        })
    return categories


def get_category_entries(category_key):
    """
    Get all entries for a specific category.

    Args:
        category_key (str): The category key to look up.

    Returns:
        dict or None: Category data with entries, or None if not found.
    """
    if category_key in KNOWLEDGE_BASE:
        return KNOWLEDGE_BASE[category_key]
    return None


def generate_ai_response(query):
    """
    Generate an AI-powered response by analyzing the query and finding
    the best matching knowledge base entries.

    If no good match is found, returns a helpful fallback message
    with suggestions.

    Args:
        query (str): The user's question or issue description.

    Returns:
        dict: Response containing the answer, category, and confidence level.
    """
    results = search_knowledge_base(query)

    if results and results[0]["score"] >= 0.5:
        # High confidence match
        best_match = results[0]
        response = {
            "status": "found",
            "confidence": "high" if best_match["score"] >= 0.8 else "medium",
            "answer": best_match["answer"],
            "question": best_match["question"],
            "category": best_match["category"],
            "icon": best_match["icon"],
            "severity": best_match["severity"],
            "related": []
        }

        # Add related topics (other matches)
        for result in results[1:4]:
            response["related"].append({
                "question": result["question"],
                "category": result["category"]
            })

        return response

    elif results and results[0]["score"] >= 0.3:
        # Partial match — suggest possible topics
        best_match = results[0]
        response = {
            "status": "partial",
            "confidence": "low",
            "answer": (
                f"I found a possible match for your question. "
                f"Here's what I have on a related topic:\n\n"
                f"{best_match['answer']}"
            ),
            "question": best_match["question"],
            "category": best_match["category"],
            "icon": best_match["icon"],
            "severity": best_match["severity"],
            "related": []
        }

        for result in results[1:4]:
            response["related"].append({
                "question": result["question"],
                "category": result["category"]
            })

        return response

    else:
        # No match found
        categories = get_all_categories()
        category_list = ", ".join([f"{c['icon']} {c['title']}" for c in categories])

        return {
            "status": "not_found",
            "confidence": "none",
            "answer": (
                "I couldn't find a specific answer to your question in my "
                "knowledge base. Here's what I can help with:\n\n"
                f"Available categories: {category_list}\n\n"
                "You can also:\n"
                "- Try rephrasing your question with different keywords\n"
                "- Browse the categories above for related topics\n"
                "- Submit a support ticket for personalized assistance\n"
                "- Contact IT support directly at ext. 4357"
            ),
            "question": "No matching topic found",
            "category": "General",
            "icon": "❓",
            "severity": "low",
            "related": []
        }
