import json

def get_html_head():
    return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cyber Law & Intellectual Property - Ultimate Guide</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@500;700&display=swap" rel="stylesheet">
    <style>
        :root { --bg-gradient-start: #0f172a; --bg-gradient-end: #1e1e3f; --accent-glow: #38bdf8; --highlight: #c084fc; --green: #34d399; --red: #f87171; }
        body { font-family: 'Inter', sans-serif; background: linear-gradient(135deg, var(--bg-gradient-start), var(--bg-gradient-end)) fixed; color: #e2e8f0; margin: 0; padding: 40px 20px; display: flex; justify-content: center; line-height: 1.6; }
        .container { max-width: 1000px; width: 100%; }
        h1 { font-family: 'Outfit'; font-size: 3rem; text-align: center; margin-bottom: 10px; background: -webkit-linear-gradient(right, var(--accent-glow), var(--highlight)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .subtitle { text-align: center; color: #94a3b8; margin-bottom: 40px; font-size: 1.2rem; }
        .questions-card { background: rgba(15, 23, 42, 0.8); backdrop-filter: blur(20px); border: 1px solid rgba(56, 189, 248, 0.4); border-radius: 20px; padding: 40px; box-shadow: 0 10px 50px rgba(0,0,0,0.5); }
        .q-unit-section { margin-bottom: 40px; }
        .q-unit-header { color: var(--accent-glow); font-family: 'Outfit'; font-size: 1.8rem; border-bottom: 2px solid rgba(56,189,248,0.3); padding-bottom: 10px; margin-bottom: 20px; }
        .q-item { background: rgba(0,0,0,0.3); border-radius: 12px; padding: 20px; margin-bottom: 20px; border-left: 4px solid var(--highlight); transition: all 0.3s ease; }
        .q-item:hover { transform: translateX(5px); background: rgba(0,0,0,0.5); border-color: var(--accent-glow); }
        .q-text { font-size: 1.25rem; color: #fff; font-weight: 600; margin-bottom: 0; display: flex; align-items: flex-start; gap: 15px; cursor: pointer; position: relative; padding-right: 40px; user-select: none; }
        .q-text::after { content: '+'; position: absolute; right: 10px; top: 0; font-size: 2rem; color: var(--accent-glow); transition: transform 0.3s ease; }
        .q-item.active .q-text::after { content: '−'; transform: rotate(180deg); }
        .q-badge { background: linear-gradient(135deg, #ef4444, #991b1b); color: white; padding: 4px 10px; border-radius: 6px; font-size: 0.8rem; font-weight: 800; flex-shrink: 0; margin-top: 4px; box-shadow: 0 2px 10px rgba(239,68,68,0.3); }
        .s-badge { background: linear-gradient(135deg, #3b82f6, #1d4ed8); color: white; padding: 4px 10px; border-radius: 6px; font-size: 0.8rem; font-weight: 800; flex-shrink: 0; margin-top: 4px; box-shadow: 0 2px 10px rgba(59,130,246,0.3); }
        .q-ans { max-height: 0; opacity: 0; overflow: hidden; transition: all 0.5s ease; }
        .q-item.active .q-ans { max-height: 8000px; opacity: 1; margin-top: 20px; }
        .q-ans-inner { padding: 10px 10px 10px 45px; }
        @media(max-width: 768px) { .q-ans-inner { padding-left: 0; } .q-text { font-size: 1.1rem; } }
        
        .long-ans p { margin-bottom: 12px; font-size: 1.05rem; color: #cbd5e1; text-align: justify; }
        .long-ans h4 { color: #38bdf8; font-size: 1.2rem; margin-top: 25px; margin-bottom: 12px; border-bottom: 1px dashed rgba(56,189,248,0.3); padding-bottom: 6px; font-family: 'Outfit', sans-serif; }
        .long-ans ul { margin-bottom: 20px; padding-left: 25px; }
        .long-ans li { margin-bottom: 12px; color: #94a3b8; font-size: 1.05rem; line-height: 1.6; }
        .long-ans li strong { color: #e2e8f0; font-weight: 600; }
        .long-ans .highlight-box { background: rgba(52, 211, 153, 0.1); border-left: 4px solid #34d399; padding: 15px; border-radius: 4px; margin: 20px 0; }
        .long-ans .highlight-box p { margin: 0; color: #a7f3d0; font-size: 0.95rem; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Ultimate Exam Mastery: Cyber Law & IPR</h1>
        <p class="subtitle">100% Syllabus Coverage + PYQs (Long-Form Answers for 8/16-Mark Questions)</p>
        <div class="questions-card">
"""

def get_html_tail():
    return """
        </div>
    </div>
    <script>
        document.addEventListener('DOMContentLoaded', () => {
            document.querySelectorAll('.q-item').forEach(item => {
                item.querySelector('.q-text').addEventListener('click', () => {
                    item.classList.toggle('active');
                });
            });
        });
    </script>
</body>
</html>
"""

def build_q_block(badge_class, badge_text, question, answer_html):
    return f"""
                <div class="q-item">
                    <div class="q-text"><span class="{badge_class}">{badge_text}</span> {question}</div>
                    <div class="q-ans">
                        <div class="q-ans-inner">
                            <div class="long-ans">
                                {answer_html}
                            </div>
                        </div>
                    </div>
                </div>
"""

units = [
    {
        "title": "UNIT 1: Introduction to Cybercrimes",
        "questions": [
            {
                "badge_class": "q-badge", "badge_text": "PYQ - 8 MARKS",
                "question": "What are the main categories of cybercrime? Provide detailed examples of each category.",
                "answer": """
                    <p><strong>Introduction:</strong> Cybercrime is not a monolith; it encompasses a wide variety of illegal activities carried out using digital networks or devices. To effectively combat and legislate against these activities, law enforcement and legal frameworks categorize cybercrimes based on the target of the crime. The four primary categories are crimes against individuals, property, organizations/government, and society.</p>
                    
                    <h4>1. Cybercrimes Against Individuals</h4>
                    <p>These crimes directly target a single person to cause financial, psychological, or physical harm.</p>
                    <ul>
                        <li><strong>Cyber Harassment and Stalking:</strong> Repeatedly using electronic communications to harass or frighten someone. Example: Following a victim across social media platforms, sending threatening emails, and creating fake profiles to defame them.</li>
                        <li><strong>Phishing and Spoofing:</strong> Deceiving an individual into revealing sensitive information. Example: An attacker sends an email appearing to be from a legitimate bank, tricking the user into entering their login credentials on a fake website.</li>
                        <li><strong>Identity Theft:</strong> Stealing personal information (like Aadhar or Social Security numbers) to impersonate the victim for financial gain. Example: Opening fake credit card accounts using someone else's identity.</li>
                    </ul>

                    <h4>2. Cybercrimes Against Property</h4>
                    <p>These crimes target the digital or physical property of individuals or corporations, often resulting in financial loss or data destruction.</p>
                    <ul>
                        <li><strong>Hacking and Unauthorized Access:</strong> Gaining illegal entry into a computer system to steal or modify data. Example: Accessing a company's internal database to steal proprietary source code.</li>
                        <li><strong>Ransomware:</strong> Encrypting a victim's files and demanding payment for the decryption key. Example: The WannaCry attack that locked hospital databases until a ransom in Bitcoin was paid.</li>
                        <li><strong>Intellectual Property Theft:</strong> Illegally copying or distributing copyrighted material. Example: Software piracy or distributing unreleased movies online.</li>
                    </ul>

                    <h4>3. Cybercrimes Against Organizations / Government</h4>
                    <p>These are large-scale attacks aimed at compromising national security or causing massive disruption to public infrastructure.</p>
                    <ul>
                        <li><strong>Cyber Terrorism:</strong> Attacks meant to cause panic or physical harm to advance a political agenda. Example: Hacking into a city's power grid to cause a widespread blackout.</li>
                        <li><strong>Cyber Espionage:</strong> State-sponsored hacking to steal state secrets or advanced military technology from rival nations.</li>
                        <li><strong>Denial of Service (DoS) Attacks:</strong> Flooding a government website with traffic to render it inaccessible to legitimate citizens.</li>
                    </ul>

                    <h4>4. Cybercrimes Against Society</h4>
                    <p>These crimes affect large groups of people or degrade the moral fabric of society.</p>
                    <ul>
                        <li><strong>Child Pornography:</strong> The creation, distribution, and consumption of exploitative material involving minors, which is strictly prohibited globally.</li>
                        <li><strong>Financial Scams and Frauds:</strong> Large-scale Ponzi schemes, lottery scams, and crypto frauds targeting thousands of unsuspecting victims simultaneously.</li>
                        <li><strong>Cyber Trafficking:</strong> Using the dark web to facilitate the trafficking of drugs, weapons, or human beings.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> Understanding these categories is essential for framing appropriate legal responses. The IT Act of 2000 in India provides specific provisions tailored to each of these categories, ensuring that the punishment aligns with the magnitude and target of the cybercrime.</p>
                """
            },
            {
                "badge_class": "q-badge", "badge_text": "PYQ - 8 MARKS",
                "question": "What are the most common types of cybercrimes targeting mobile devices, and how do they differ from traditional computer-based cybercrimes?",
                "answer": """
                    <p><strong>Introduction:</strong> With the global shift towards smartphone dependency, cybercriminals have pivoted heavily towards mobile-centric attack vectors. Mobile devices present a unique landscape because they combine computing power with constant internet connectivity, location tracking, and cellular networks. Understanding the difference between mobile and traditional cybercrimes is crucial for modern cybersecurity.</p>
                    
                    <h4>1. Common Cybercrimes Targeting Mobile Devices</h4>
                    <ul>
                        <li><strong>Smishing (SMS Phishing):</strong> Unlike traditional email phishing, smishing uses text messages. Attackers send SMS with malicious links claiming your bank account is blocked or a package is delayed, exploiting the inherent trust users place in SMS.</li>
                        <li><strong>Malicious Applications:</strong> Attackers upload fake apps to third-party stores or even bypass official app store (Google Play/App Store) security. Once installed, these apps request excessive permissions to steal contacts, read OTPs, and track locations.</li>
                        <li><strong>SIM Swapping:</strong> The attacker convinces the telecom provider to transfer the victim's phone number to a new SIM card. This completely bypasses SMS-based Two-Factor Authentication (2FA), allowing hackers to empty bank accounts.</li>
                        <li><strong>Rogue Wi-Fi Hotspots (Evil Twin):</strong> Mobile devices automatically connect to familiar-sounding open Wi-Fi networks (e.g., "Free Airport WiFi"). Attackers set up fake hotspots to intercept unencrypted traffic (Man-in-the-Middle attack).</li>
                        <li><strong>Mobile Ransomware:</strong> Malicious software that locks the device screen or encrypts personal photos and documents, demanding a ransom (often via cryptocurrency or gift cards) to restore access.</li>
                    </ul>

                    <h4>2. Differences Between Mobile and Traditional Computer Cybercrimes</h4>
                    <ul>
                        <li><strong>Attack Vector:</strong> Traditional computer crimes heavily rely on executable files (.exe) and complex network intrusions. Mobile attacks rely more on social engineering, malicious apps (.apk), and exploiting SMS/Cellular protocols.</li>
                        <li><strong>Sensors and Data:</strong> Mobile devices possess GPS, cameras, microphones, and accelerometers. Compromising a mobile device yields real-time physical location data and constant surveillance capabilities, which is rarer in desktop compromises.</li>
                        <li><strong>Authentication Bypassing:</strong> Mobile phones are the primary hub for OTPs (One Time Passwords). A compromised desktop might still require an OTP sent to a phone, but a compromised phone gives the attacker immediate access to both the credentials and the OTP.</li>
                        <li><strong>User Behavior:</strong> Users are generally less cautious on mobile devices. The smaller screen makes it harder to inspect URLs for phishing, and users quickly click through app permission requests without reading them.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> While the end goal of financial gain or data theft remains the same, the methodology for mobile cybercrime is vastly different. Security strategies must evolve from merely using traditional desktop antivirus to securing cellular networks, implementing zero-trust app models, and utilizing hardware-backed authentication (like physical security keys) instead of SMS OTPs.</p>
                """
            },
            {
                "badge_class": "q-badge", "badge_text": "PYQ - 8 MARKS",
                "question": "What are the different types of financial fraud, and how do they differ in terms of methods and targets?",
                "answer": """
                    <p><strong>Introduction:</strong> Financial fraud in cyberspace is a multi-billion dollar illicit industry. As banking systems and payment gateways have digitized, criminals have developed highly sophisticated methods to siphon funds from individuals, corporations, and governments. These frauds vary significantly based on the technical method employed and the specific demographic targeted.</p>

                    <h4>1. Types of Financial Fraud and Their Methods</h4>
                    <ul>
                        <li><strong>Credit/Debit Card Fraud (Carding and Skimming):</strong> 
                            <br><em>Method:</em> Criminals use physical devices (skimmers) on ATMs to copy card details, or buy stolen card databases from the dark web (carding). They then make unauthorized online purchases or create cloned physical cards.
                        </li>
                        <li><strong>UPI and Digital Wallet Fraud:</strong>
                            <br><em>Method:</em> Very prominent in India. Scammers pose as buyers on platforms like OLX, claiming they are sending money via UPI. Instead, they send a "Collect Request" (Require PIN to send money, not receive). The victim enters their PIN expecting to receive money, but the funds are deducted.
                        </li>
                        <li><strong>Business Email Compromise (BEC):</strong>
                            <br><em>Method:</em> Highly sophisticated. Attackers hack or spoof the email account of a CEO or Chief Financial Officer. They then send an urgent email to the accounts department instructing them to wire a large sum of money to a "new supplier's" bank account, which is actually controlled by the hacker.
                        </li>
                        <li><strong>Investment and Crypto Scams (Pig Butchering):</strong>
                            <br><em>Method:</em> Scammers build a long-term relationship with the victim (often via dating apps or social media). They slowly convince the victim to invest in a fake cryptocurrency platform that shows fake massive returns. Once the victim invests a large sum, the scammer disappears.
                        </li>
                        <li><strong>Banking Trojans:</strong>
                            <br><em>Method:</em> Malware secretly installed on a user's device. When the user opens their legitimate banking app, the Trojan creates an invisible overlay screen. The user types their credentials into the overlay, handing them directly to the hacker.
                        </li>
                    </ul>

                    <h4>2. Difference in Targets</h4>
                    <ul>
                        <li><strong>Individual Targets:</strong> UPI frauds, investment scams, and standard phishing primarily target everyday citizens. These attacks rely heavily on manipulating human emotion—greed (lottery scams), fear (fake police calls), or lack of technical knowledge (elderly populations). The monetary yield per attack is lower, but the volume of attacks is massive.</li>
                        <li><strong>Corporate/Organizational Targets:</strong> BEC and ransomware target businesses and government entities. These require deep reconnaissance, understanding of the target's corporate hierarchy, and exploiting network vulnerabilities. The volume of attacks is lower, but a single successful attack can yield millions of dollars.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> Financial frauds span the spectrum from simple social engineering tricks played on vulnerable individuals to highly orchestrated network breaches targeting multi-national corporations. Combating this requires a combination of robust technological safeguards (like AI-driven anomaly detection in banking) and widespread public awareness campaigns.</p>
                """
            },
            {
                "badge_class": "s-badge", "badge_text": "SYLLABUS - EXPECTED",
                "question": "Explain Social Engineering techniques in detail. Why is it considered the weakest link in cyber security?",
                "answer": """
                    <p><strong>Introduction:</strong> In the realm of cybersecurity, attacking a properly configured firewall or a 256-bit encrypted database is incredibly difficult and time-consuming. Instead, hackers target the human element. Social Engineering is the psychological manipulation of people into performing actions or divulging confidential information. It is famously called "hacking the human mind" and is widely considered the weakest link in any security posture.</p>

                    <h4>1. Key Social Engineering Techniques</h4>
                    <ul>
                        <li><strong>Phishing:</strong> The most common form. Attackers send fraudulent emails that appear to come from a reputable source (e.g., a bank, Netflix, or HR department). The goal is to trick the recipient into clicking a malicious link, downloading malware, or entering login credentials on a fake webpage.
                        <br><em>Sub-type: Spear Phishing</em> - A highly targeted phishing attack aimed at a specific individual, using customized information gathered from their social media to make the email incredibly convincing.</li>
                        
                        <li><strong>Vishing (Voice Phishing):</strong> The attacker uses phone calls to manipulate the victim. They often spoof caller ID to appear as a legitimate entity, such as tax authorities or bank fraud departments, creating a sense of urgency to extract passwords, OTPs, or financial details over the phone.</li>
                        
                        <li><strong>Baiting:</strong> This involves dangling something desirable in front of the victim. 
                        <br><em>Digital Baiting:</em> Offering a free movie download that actually contains malware. 
                        <br><em>Physical Baiting:</em> Leaving a malware-infected USB drive labeled "Executive Salaries Q4" in the company parking lot, relying on an employee's curiosity to plug it into the corporate network.</li>
                        
                        <li><strong>Pretexting:</strong> The attacker creates an elaborate fabricated scenario (a pretext) to steal information. For example, an attacker might pretend to be an IT support technician needing the user's password to "fix an urgent server issue." It relies heavily on building a false sense of trust.</li>
                        
                        <li><strong>Tailgating (Piggybacking):</strong> A physical social engineering attack where an unauthorized person follows an authorized employee into a restricted area (e.g., catching a door before it closes or pretending to have forgotten their ID badge while carrying a large box).</li>
                    </ul>

                    <h4>2. Why is it the Weakest Link?</h4>
                    <ul>
                        <li><strong>Human Emotion:</strong> Social engineering bypasses technical controls by exploiting fundamental human traits: fear (urgent warnings), greed (free prizes), curiosity, and the desire to be helpful (holding the door for a stranger).</li>
                        <li><strong>Lack of Patching:</strong> You can apply a software patch to fix a server vulnerability in minutes, but you cannot "patch" human gullibility. It requires continuous, engaging, and updated security awareness training.</li>
                        <li><strong>Bypass of Security Infrastructure:</strong> If a hacker convinces an employee with administrative rights to hand over their password, the hacker logs in legitimately. Firewalls, intrusion detection systems, and antivirus software will not trigger an alert because the login appears normal.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> As technical perimeters become stronger, social engineering will continue to rise. Organizations must implement a "Zero Trust" architecture and foster a security culture where employees are encouraged to question and verify unusual requests, even if they appear to come from the CEO.</p>
                """
            }
        ]
    },
    {
        "title": "UNIT 2: Cybercrime and Cyber Law",
        "questions": [
            {
                "badge_class": "q-badge", "badge_text": "PYQ - 8 MARKS",
                "question": "What are the main objectives of the Information Technology Act, 2000, and how does it address issues related to electronic transactions and cyber security?",
                "answer": """
                    <p><strong>Introduction:</strong> The Information Technology (IT) Act, 2000, is the primary law in India dealing with cybercrime and electronic commerce. Enacted based on the United Nations Commission on International Trade Law (UNCITRAL) Model Law on E-Commerce, it revolutionized the legal landscape by bringing digital activities under the purview of Indian law.</p>

                    <h4>1. Main Objectives of the IT Act, 2000</h4>
                    <ul>
                        <li><strong>Legal Recognition of E-Commerce:</strong> To provide legal validation for transactions carried out by means of electronic data interchange and other means of electronic communication, facilitating an alternative to paper-based methods of communication and storage of information.</li>
                        <li><strong>Legal Recognition of Digital Signatures:</strong> To give legal sanctity to digital signatures for the authentication of any information or matter which requires authentication under any law.</li>
                        <li><strong>Electronic Filing:</strong> To facilitate the electronic filing of documents with Government agencies and departments, promoting e-governance.</li>
                        <li><strong>Electronic Storage:</strong> To legally recognize the keeping of books of accounts by bankers in electronic form.</li>
                        <li><strong>Amending Traditional Laws:</strong> To amend older acts (like the Indian Penal Code, the Indian Evidence Act 1872, and the Bankers' Books Evidence Act 1891) to make them compatible with the digital era.</li>
                    </ul>

                    <h4>2. Addressing Electronic Transactions</h4>
                    <ul>
                        <li><strong>Section 4 (Legal recognition of electronic records):</strong> Ensures that information rendered in electronic form is legally treated as equivalent to written/printed documents.</li>
                        <li><strong>Section 5 (Digital Signatures):</strong> Provides that electronic records can be authenticated using asymmetric crypto systems and hash functions, making online contracts legally binding and non-repudiable.</li>
                        <li><strong>Certifying Authorities (CCA):</strong> The act establishes the Controller of Certifying Authorities to regulate the issuance of digital signature certificates, ensuring trust in digital transactions.</li>
                    </ul>

                    <h4>3. Addressing Cyber Security and Offenses</h4>
                    <p>The Act creates a strict penal framework to deter and punish cybercriminals:</p>
                    <ul>
                        <li><strong>Section 43 (Damage to computer systems):</strong> Imposes hefty penalties for unauthorized access, downloading data without permission, introducing computer viruses, or disrupting computer systems.</li>
                        <li><strong>Section 66 (Hacking & Fraud):</strong> Criminalizes hacking, identity theft, cheating by personation, and sending offensive messages through communication services.</li>
                        <li><strong>Section 66F (Cyber Terrorism):</strong> One of the most stringent sections (added via the 2008 amendment), prescribing up to life imprisonment for acts threatening the unity, integrity, or security of India through digital means.</li>
                        <li><strong>Section 70 (Protected Systems):</strong> Allows the government to declare specific computer networks (like banking or defense grids) as 'Protected Systems'. Unauthorized access to these results in severe punishment.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> The IT Act 2000 transitioned India from a paper-based legal system into the digital age. While it has been amended to address emerging threats, it remains the foundational pillar ensuring that electronic transactions are secure, legally valid, and that digital miscreants face strict judicial consequences.</p>
                """
            },
            {
                "badge_class": "q-badge", "badge_text": "PYQ - 4 MARKS",
                "question": "What are zero days and zero click attacks?",
                "answer": """
                    <p><strong>Introduction:</strong> In the spectrum of modern attack vectors, zero-day and zero-click attacks represent the highest tier of sophistication. These attacks are extremely dangerous because they bypass traditional security defenses and require minimal or no errors from the victim to succeed.</p>

                    <h4>1. Zero-Day Attack</h4>
                    <p>A "Zero-Day" refers to a newly discovered software vulnerability that is unknown to the vendor (the creators of the software) and for which no patch or fix exists.</p>
                    <ul>
                        <li><strong>The Concept:</strong> The term "zero-day" means the software developers have had "zero days" to fix the problem before it is actively exploited by hackers.</li>
                        <li><strong>How it Works:</strong> Hackers discover a flaw in a popular software (like Windows, iOS, or Chrome). Instead of reporting it, they secretly write an exploit to take advantage of this flaw. They launch the attack while the public and the vendor are completely unaware.</li>
                        <li><strong>Impact:</strong> Since no antivirus or patch exists to stop it, zero-day exploits are highly prized and can be sold for millions of dollars on the dark web or to state-sponsored intelligence agencies. The Stuxnet worm, which sabotaged Iran's nuclear program, utilized multiple zero-day vulnerabilities.</li>
                    </ul>

                    <h4>2. Zero-Click Attack</h4>
                    <p>A "Zero-Click" attack is a highly advanced method of compromising a device without requiring the victim to perform any action (no clicking links, no downloading files).</p>
                    <ul>
                        <li><strong>The Concept:</strong> Traditional malware requires user interaction—you have to click a phishing link or open a malicious PDF. A zero-click exploit bypasses this entirely, infecting the device invisibly over the network.</li>
                        <li><strong>How it Works:</strong> These attacks typically exploit vulnerabilities in applications that process data automatically in the background, such as SMS, iMessage, WhatsApp, or VoLTE calling. For example, an attacker sends a specially crafted hidden message. When the phone receives it, the messaging app tries to process the data, triggering the flaw and installing spyware.</li>
                        <li><strong>Example (Pegasus):</strong> The infamous Pegasus spyware developed by the NSO Group frequently utilized zero-click exploits. A victim could simply receive a missed WhatsApp call, and the phone would be completely compromised without the victim ever touching the screen.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> Zero-day and zero-click attacks are the apex predators of cyber threats. Defending against them is exceptionally difficult and requires a paradigm shift towards behavioral analytics, zero-trust network architecture, and rapid incident response protocols rather than just relying on standard antivirus signatures.</p>
                """
            },
            {
                "badge_class": "s-badge", "badge_text": "SYLLABUS - EXPECTED",
                "question": "Discuss Ransomware attacks in detail and how organizations can protect themselves.",
                "answer": """
                    <p><strong>Introduction:</strong> Ransomware is a type of malicious software designed to block access to a computer system or data until a sum of money is paid. It has evolved into one of the most lucrative and destructive forms of cybercrime, bringing massive corporations, hospitals, and even city governments to a standstill.</p>

                    <h4>1. The Mechanics of a Ransomware Attack</h4>
                    <ul>
                        <li><strong>Infection Vector:</strong> The attack usually begins via a phishing email with a malicious attachment, exploiting vulnerable remote desktop protocols (RDP), or visiting a compromised website.</li>
                        <li><strong>Execution and Encryption:</strong> Once inside, the malware silently maps the network and identifies critical files, databases, and backups. It then uses military-grade encryption algorithms (like AES or RSA) to lock these files. The original files are deleted, leaving only the encrypted versions.</li>
                        <li><strong>The Extortion (Ransom Note):</strong> The user's screen is locked with a message demanding payment, usually in cryptocurrency (Bitcoin/Monero) to maintain anonymity, in exchange for the decryption key.</li>
                        <li><strong>Double Extortion:</strong> Modern ransomware gangs (like LockBit or Conti) don't just encrypt data; they steal it first. If the victim refuses to pay the ransom or tries to restore from backups, the hackers threaten to leak sensitive corporate data or customer records to the public.</li>
                    </ul>

                    <h4>2. Impact on Organizations</h4>
                    <ul>
                        <li><strong>Operational Paralysis:</strong> Businesses cannot access client data, billing systems, or internal communications, halting operations entirely.</li>
                        <li><strong>Financial Loss:</strong> Beyond the ransom demand itself (which can be millions of dollars), organizations suffer massive losses from downtime, lost revenue, and system rebuilding costs.</li>
                        <li><strong>Reputational Damage:</strong> Customers lose trust in companies that fail to protect their sensitive data, leading to long-term brand degradation and potential lawsuits.</li>
                    </ul>

                    <h4>3. Protection and Mitigation Strategies</h4>
                    <ul>
                        <li><strong>Robust Backup Strategy (The 3-2-1 Rule):</strong> Maintain 3 copies of data, on 2 different media formats, with 1 copy stored offline or offsite. Offline backups cannot be encrypted by network-spreading ransomware.</li>
                        <li><strong>Network Segmentation:</strong> Divide the corporate network into distinct zones. If a workstation is infected, segmentation prevents the ransomware from easily spreading to critical servers or other departments.</li>
                        <li><strong>Zero Trust Architecture and MFA:</strong> Implement Multi-Factor Authentication for all accounts, especially remote access. Ensure that users only have the minimum privileges necessary to do their jobs (Principle of Least Privilege).</li>
                        <li><strong>Employee Training:</strong> Conduct regular anti-phishing training to ensure employees can spot the malicious emails that often serve as the initial entry point.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> Ransomware has transitioned from a nuisance to a global security crisis. Organizations must operate under the assumption of "when, not if" an attack will occur. Paying the ransom is strongly discouraged by law enforcement, making robust offline backups and proactive network security the only true defense.</p>
                """
            }
        ]
    },
    {
        "title": "UNIT 3: Social Media Overview and Security",
        "questions": [
            {
                "badge_class": "q-badge", "badge_text": "PYQ - 8 MARKS",
                "question": "Explain about the various laws regarding the posting of inappropriate content.",
                "answer": """
                    <p><strong>Introduction:</strong> The explosion of social media has democratized publishing, allowing anyone to broadcast content globally. However, this freedom is often misused to spread hate speech, obscenity, defamation, and misinformation. To counter this, Indian law provides a robust framework combining the Information Technology Act and the Indian Penal Code to penalize the posting of inappropriate content.</p>

                    <h4>1. Provisions under the Information Technology (IT) Act, 2000</h4>
                    <p>The IT Act contains specific sections targeting digital content:</p>
                    <ul>
                        <li><strong>Section 67 (Publishing Obscene Material):</strong> This section criminalizes the publishing or transmitting of material in electronic form that is lascivious or appeals to the prurient interest. Punishment includes imprisonment up to 3 years and a fine up to ₹5 lakh for first conviction.</li>
                        <li><strong>Section 67A (Sexually Explicit Content):</strong> A much stricter provision dealing with material containing sexually explicit acts or conduct. This carries a heavier penalty, including imprisonment up to 5 years and fines up to ₹10 lakh.</li>
                        <li><strong>Section 67B (Child Pornography):</strong> Specifically targets the heinous crime of publishing, transmitting, or browsing material depicting children in sexually explicit acts. It also penalizes the facilitation of such abuse online, with imprisonment up to 5 years.</li>
                        <li><strong>Section 66E (Violation of Privacy):</strong> Capturing, publishing, or transmitting the image of a private area of any person without their consent is a punishable offense under this section.</li>
                    </ul>

                    <h4>2. Provisions under the Indian Penal Code (IPC), 1860</h4>
                    <p>Traditional laws apply equally to the digital space:</p>
                    <ul>
                        <li><strong>Section 499 & 500 (Defamation):</strong> Posting false, derogatory content on platforms like Twitter or Facebook that harms a person's reputation constitutes cyber defamation. It is punishable with simple imprisonment for up to 2 years, or with fine, or both.</li>
                        <li><strong>Section 153A (Promoting Enmity):</strong> Posting content that promotes enmity between different groups on grounds of religion, race, place of birth, or language, and doing acts prejudicial to maintenance of harmony. This is heavily invoked against inflammatory social media posts that incite riots.</li>
                        <li><strong>Section 509 (Insulting the Modesty of a Woman):</strong> Any word, gesture, or act (including digital posts, comments, or memes) intended to insult the modesty of a woman can be prosecuted under this section.</li>
                    </ul>

                    <h4>3. The Intermediary Guidelines and Digital Media Ethics Code Rules, 2021</h4>
                    <ul>
                        <li><strong>Platform Accountability:</strong> Social media platforms (Intermediaries) like Facebook, WhatsApp, and X are granted "Safe Harbor" (immunity from user-generated content) under Section 79 of the IT Act. However, the 2021 rules mandate that to retain this immunity, platforms must strictly adhere to due diligence.</li>
                        <li><strong>Takedown Mechanisms:</strong> Platforms must take down unlawful content (especially concerning national security or sexually explicit material) within specific tight timeframes (e.g., 24 hours for non-consensual explicit images) upon receiving a court order or government notification.</li>
                        <li><strong>Grievance Redressal:</strong> Significant Social Media Intermediaries must appoint a Resident Grievance Officer in India to handle user complaints regarding inappropriate content.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> The legal framework governing online content in India is comprehensive, striking a delicate balance between the fundamental right to freedom of speech and expression (Article 19) and the necessity to maintain public order, decency, and individual dignity in cyberspace.</p>
                """
            },
            {
                "badge_class": "s-badge", "badge_text": "SYLLABUS - EXPECTED",
                "question": "What are the major privacy and security issues specific to online social networks? Discuss best practices for safe usage.",
                "answer": """
                    <p><strong>Introduction:</strong> Online Social Networks (OSNs) like Instagram, Facebook, and LinkedIn thrive on data sharing. While they offer unprecedented connectivity, their core business model—monetizing user data—creates inherent and severe privacy and security vulnerabilities. Users unknowingly expose themselves to psychological, physical, and digital risks.</p>

                    <h4>1. Major Privacy and Security Issues</h4>
                    <ul>
                        <li><strong>Data Mining and Profiling:</strong> OSNs track not just what you post, but what you click, how long you look at an image, and your physical location. This data creates deeply accurate psychological profiles, which are sold to advertisers or misused for political manipulation (e.g., the Cambridge Analytica scandal).</li>
                        <li><strong>Cyberbullying and Trolling:</strong> The perceived anonymity of the internet empowers individuals to harass, demean, and threaten others. This is particularly prevalent and damaging among teenagers, leading to severe mental health issues.</li>
                        <li><strong>Social Engineering and Spear Phishing:</strong> Hackers use the abundant personal information available on a user’s profile (pet names, birth dates, high school names) to guess passwords, answer security questions, or craft highly convincing, personalized phishing emails.</li>
                        <li><strong>Identity Theft and Cloning:</strong> Malicious actors easily download profile pictures and copy bio information to create fake, identical profiles. They then send friend requests to the victim's network to run scams (like asking for urgent money) or ruin the victim's reputation.</li>
                        <li><strong>Location Tracking and Physical Danger:</strong> Features like "Check-ins", Snap Map, or simply posting vacation photos in real-time advertise to criminals exactly where a user is, and consequently, that their home is currently empty and vulnerable to burglary.</li>
                    </ul>

                    <h4>2. Best Practices for Safe Social Media Use</h4>
                    <p>To mitigate these risks, users must adopt a proactive, defensive posture regarding their digital footprint:</p>
                    <ul>
                        <li><strong>Strict Privacy Settings:</strong> Never use the default settings. Configure accounts so that only accepted friends/connections can see posts, photos, and personal details. Disable public search engine indexing of the profile.</li>
                        <li><strong>Mindful Sharing (Think Before You Post):</strong> Avoid oversharing. Never post pictures containing sensitive background information (like a house number, school uniform logo, or ID badge). Wait until returning from a vacation to post the photos.</li>
                        <li><strong>Implement Strong Security Protocols:</strong> Use complex, unique passwords for every social media account. <strong>Crucially, enable Multi-Factor Authentication (MFA)</strong> using an authenticator app, ensuring that even if a password is breached, the account cannot be accessed.</li>
                        <li><strong>Audit Third-Party App Permissions:</strong> Users frequently use their social media accounts to log into external websites or play quizzes. Regularly review and revoke permissions for apps that request access to friends lists, email addresses, or timeline posting rights.</li>
                        <li><strong>Skepticism Towards Requests:</strong> Verify friend requests, even if they appear to be from known individuals (to combat cloning). Never click on suspicious links sent via direct messages, even from trusted friends, as their account may have been compromised.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> Social media is a powerful tool, but users essentially trade their privacy for the service. By understanding the underlying mechanics of data harvesting and implementing rigorous personal security hygiene, users can enjoy the benefits of connectivity while minimizing their exposure to cyber threats.</p>
                """
            }
        ]
    },
    {
        "title": "UNIT 4: Intellectual Property Rights (IPR)",
        "questions": [
            {
                "badge_class": "q-badge", "badge_text": "PYQ - 4 MARKS",
                "question": "Define the terms: Patents, Copyrights & Trademarks with examples.",
                "answer": """
                    <p><strong>Introduction:</strong> Intellectual Property Rights (IPR) are legal rights granted to creators and inventors to protect their creations of the mind. These rights provide exclusive control over the commercial exploitation of their work for a specified period, fostering innovation and economic growth. The three foundational pillars of IPR are Patents, Copyrights, and Trademarks.</p>

                    <h4>1. Patents</h4>
                    <p>A patent is an exclusive statutory right granted by the government to an inventor for a limited period (usually 20 years), in exchange for the full public disclosure of an invention.</p>
                    <ul>
                        <li><strong>Criteria:</strong> To be patentable, an invention must be <em>novel</em> (new), involve an <em>inventive step</em> (non-obvious to an expert in the field), and have <em>industrial applicability</em> (useful).</li>
                        <li><strong>Protection:</strong> It prevents others from making, using, offering for sale, selling, or importing the patented invention without permission.</li>
                        <li><strong>Example:</strong> The complex chemical formulation of a new life-saving drug, or the specific hardware mechanism of the touch screen on an iPhone.</li>
                    </ul>

                    <h4>2. Copyrights</h4>
                    <p>Copyright is a legal right that protects the original expression of ideas in tangible forms. Crucially, copyright protects the <em>expression</em> of the idea, not the idea itself.</p>
                    <ul>
                        <li><strong>Scope:</strong> It covers literary works (books, computer source code), dramatic works, musical compositions, artistic works (paintings, photographs), and cinematograph films.</li>
                        <li><strong>Duration:</strong> Usually lasts for the lifetime of the author plus 60 years after their death (in India).</li>
                        <li><strong>Protection:</strong> It grants the creator exclusive rights to reproduce, distribute, perform, translate, and adapt the work.</li>
                        <li><strong>Example:</strong> J.K. Rowling's exact text in the Harry Potter books, the source code of Microsoft Windows, or the musical composition of a hit song.</li>
                    </ul>

                    <h4>3. Trademarks</h4>
                    <p>A trademark is a recognizable sign, design, logo, or expression which identifies products or services of a particular source and distinguishes them from others in the market.</p>
                    <ul>
                        <li><strong>Purpose:</strong> It protects brand identity and prevents consumer confusion. It ensures that consumers know exactly who manufactured the goods they are buying.</li>
                        <li><strong>Duration:</strong> Registered for 10 years, but can be renewed indefinitely as long as it is continuously used in commerce.</li>
                        <li><strong>Protection:</strong> Prevents competitors from using a confusingly similar mark that could deceive the public.</li>
                        <li><strong>Example:</strong> The Nike "Swoosh" logo, the brand name "Coca-Cola", or even the specific unique shape of the Coca-Cola glass bottle.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> While a single commercial product might utilize all three (e.g., a smartphone has patents for its circuitry, copyright for its operating system code, and a trademark for its brand name), each type of IPR serves a distinct legal and commercial purpose in protecting intellectual assets.</p>
                """
            },
            {
                "badge_class": "s-badge", "badge_text": "SYLLABUS - EXPECTED",
                "question": "What is the role of WIPO, TRIPS, and WTO in regulating Intellectual Property globally?",
                "answer": """
                    <p><strong>Introduction:</strong> Intellectual Property, by nature, is easily transferred across national borders. A book written in India can be illegally printed in China and sold in Europe. Therefore, a robust international framework is required to harmonize laws and ensure creators are protected globally. The three most critical entities in this international framework are WIPO, the WTO, and the TRIPS agreement.</p>

                    <h4>1. World Intellectual Property Organization (WIPO)</h4>
                    <p>WIPO is a specialized agency of the United Nations, established in 1967, dedicated to developing a balanced and accessible international IP system.</p>
                    <ul>
                        <li><strong>Administering Treaties:</strong> WIPO administers 26 international treaties that form the backbone of global IP law. Key among these are the <em>Paris Convention</em> (for industrial property like patents) and the <em>Berne Convention</em> (for literary and artistic works/copyrights).</li>
                        <li><strong>Global Registration Systems:</strong> It manages systems that simplify international filing. The <em>Patent Cooperation Treaty (PCT)</em> allows inventors to file a single international patent application, seeking protection in over 150 countries simultaneously, rather than filing separately in each nation. The <em>Madrid System</em> does the same for Trademarks.</li>
                        <li><strong>Dispute Resolution:</strong> WIPO provides arbitration and mediation services, notably the Uniform Domain-Name Dispute-Resolution Policy (UDRP), which efficiently resolves cyber-squatting disputes over internet domain names.</li>
                    </ul>

                    <h4>2. The World Trade Organization (WTO) and TRIPS</h4>
                    <p>While WIPO creates the treaties, it lacks strong enforcement mechanisms. This is where the WTO steps in. The WTO governs international trade rules.</p>
                    <ul>
                        <li><strong>The TRIPS Agreement:</strong> The Agreement on Trade-Related Aspects of Intellectual Property Rights (TRIPS) is an international legal agreement between all member nations of the WTO. It is the most comprehensive multilateral agreement on IP to date.</li>
                        <li><strong>Minimum Standards:</strong> TRIPS requires all WTO members to provide a minimum baseline of protection for IP rights. For instance, it mandated that all member countries must grant patents in <em>all</em> fields of technology (including pharmaceuticals, which India previously excluded) for a minimum of 20 years.</li>
                        <li><strong>Enforcement and Dispute Settlement:</strong> Unlike WIPO treaties, TRIPS has teeth. If a country fails to protect IP according to TRIPS standards, other nations can bring a case before the WTO's Dispute Settlement Body. If found guilty, the offending nation can face severe trade sanctions and tariffs. This economic threat forces countries to strictly enforce IP laws.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> WIPO acts as the architect, designing the treaties and infrastructure for global IP registration and capacity building. The WTO, through the TRIPS agreement, acts as the enforcer, ensuring that all nations adhere to these global standards under the threat of trade penalties, thereby creating a cohesive global IP ecosystem.</p>
                """
            }
        ]
    },
    {
        "title": "UNIT 5: Patents",
        "questions": [
            {
                "badge_class": "q-badge", "badge_text": "PYQ - 8 MARKS",
                "question": "Describe the laws relating to patents in India. Differentiate between Product Patent and Process Patent.",
                "answer": """
                    <p><strong>Introduction:</strong> Patent law in India is designed to balance the monopolistic rights of inventors with the broader public interest, particularly in sectors like healthcare and agriculture. The legal framework is primarily governed by the Patents Act, 1970, which underwent significant amendments in 1999, 2002, and 2005 to comply with the WTO's TRIPS agreement.</p>

                    <h4>1. Key Provisions of the Patents Act, 1970</h4>
                    <ul>
                        <li><strong>Criteria for Patentability:</strong> For an invention to be granted a patent in India, it must fulfill a three-pronged test:
                            <br>1. <em>Novelty:</em> It must be entirely new and not published anywhere in the world before the filing date.
                            <br>2. <em>Inventive Step:</em> It must involve a technical advancement or economic significance that is not obvious to a person skilled in that specific art.
                            <br>3. <em>Industrial Applicability:</em> It must be capable of being made or used in an industry.
                        </li>
                        <li><strong>Non-Patentable Subject Matter (Section 3 & 4):</strong> India has strict exclusions to prevent frivolous patents and protect public interests. Section 3 outlines what is NOT an invention. Examples include:
                            <br>- A mere discovery of a scientific principle.
                            <br>- A mere arrangement or rearrangement of known devices.
                            <br>- Methods of agriculture or horticulture.
                            <br>- <em>Section 3(d):</em> A crucial clause that prevents "evergreening" by pharmaceutical companies. It states that the mere discovery of a new form of a known substance which does not result in the enhancement of the known efficacy is not patentable.
                            <br>- <em>Section 3(k):</em> Mathematical methods, business methods, or computer programs <em>per se</em> or algorithms are not patentable (software is only patentable if tied to novel hardware causing a technical effect).
                        </li>
                        <li><strong>Term of Patent:</strong> The term of every patent granted in India is 20 years from the date of filing the application. After 20 years, the invention falls into the public domain.</li>
                        <li><strong>Compulsory Licensing:</strong> A safeguard mechanism where the government can mandate a patent holder to license their invention to a third party. This is done if the patented invention is not available to the public at a reasonably affordable price, or if the reasonable requirements of the public have not been satisfied (e.g., life-saving cancer drugs).</li>
                    </ul>

                    <h4>2. Product Patent vs. Process Patent</h4>
                    <p>Historically, India only granted process patents for chemicals and pharmaceuticals. The 2005 amendment introduced product patents across all fields of technology.</p>
                    
                    <div class="highlight-box">
                        <p><strong>Product Patent:</strong> Grants an absolute monopoly on the <em>final end product</em> itself, regardless of how it was manufactured. 
                        <br><em>Impact:</em> Extremely strong protection. No competitor can manufacture the exact same product, even if they invent a completely new, faster, or cheaper way to make it. This heavily favors the original inventor and is standard in developed nations.</p>
                    </div>
                    
                    <div class="highlight-box">
                        <p><strong>Process Patent:</strong> Grants a monopoly only on the <em>specific method or process</em> used to manufacture a product, not the product itself.
                        <br><em>Impact:</em> Weaker protection. A competitor can manufacture the exact same final product, provided they discover and use a different, non-infringing process to make it. This allowed the Indian generic pharmaceutical industry to reverse-engineer expensive Western drugs using different chemical pathways, making medicines affordable globally.</p>
                    </div>

                    <p><strong>Conclusion:</strong> The evolution of Indian patent law showcases a transition from a highly protective stance regarding public health (process patents only) to a globally compliant regime (product patents), balanced carefully by robust safeguards like Section 3(d) and Compulsory Licensing.</p>
                """
            },
            {
                "badge_class": "s-badge", "badge_text": "SYLLABUS - EXPECTED",
                "question": "What are the best practices for software developers and companies to protect their intellectual property rights?",
                "answer": """
                    <p><strong>Introduction:</strong> Software development is uniquely challenging from an IP perspective because code is both a creative literary expression and a functional, utilitarian process. Furthermore, the modern tech landscape heavily relies on open-source components, complicating ownership. Software companies must deploy a multi-layered IP strategy utilizing copyright, patents, trade secrets, and robust contracts to protect their core assets.</p>

                    <h4>1. Copyright Protection (The Baseline)</h4>
                    <ul>
                        <li><strong>Registering Source Code:</strong> In India and most jurisdictions, software source code and object code are protected as "literary works" under Copyright Law. Developers should officially register their code to establish a clear timestamp of creation and ownership.</li>
                        <li><strong>Protecting the UI/UX:</strong> The visual layout, graphics, and unique user interface design of the software can be protected under copyright as artistic works or under Industrial Design registrations, protecting the "look and feel" of the application.</li>
                    </ul>

                    <h4>2. Patent Protection (The High Wall)</h4>
                    <ul>
                        <li><strong>Navigating Section 3(k):</strong> In India, software <em>per se</em> (bare code or pure algorithms) is not patentable. However, if the software is tied to hardware and produces a novel "technical effect" or solves a technical problem (e.g., software that optimizes battery consumption in a specific physical sensor), it can be patented.</li>
                        <li><strong>Strategic Filing:</strong> Companies should file patents for the underlying novel architecture or unique technical processes their software executes, rather than the code itself, to block competitors from replicating the functionality.</li>
                    </ul>

                    <h4>3. Trade Secrets (The Vault)</h4>
                    <ul>
                        <li><strong>Protecting Core Algorithms:</strong> Highly complex, proprietary algorithms (like Google's Search algorithm or high-frequency trading logic) are best kept as trade secrets. Unlike patents, trade secrets do not require public disclosure and last infinitely, provided they remain secret.</li>
                        <li><strong>Enforcement via NDAs:</strong> Trade secrets are legally protected through strict Non-Disclosure Agreements (NDAs) and Non-Compete clauses signed by employees and contractors. Implementing strict physical and digital access controls (need-to-know basis) is critical.</li>
                    </ul>

                    <h4>4. Licensing and Open Source Compliance</h4>
                    <ul>
                        <li><strong>Clear EULAs:</strong> Companies must draft robust End-User License Agreements (EULAs). The software is never "sold"; it is licensed. The EULA explicitly restricts reverse engineering, decompiling, or copying the software.</li>
                        <li><strong>Open Source Audits:</strong> Modern software heavily utilizes Open Source Software (OSS). Companies must rigorously track OSS dependencies. Using a library with a strict "Copyleft" license (like the GPL) can legally force a company to release its entire proprietary source code to the public. Using permissible licenses (like MIT or Apache) is safer for commercial products.</li>
                    </ul>

                    <p><strong>Conclusion:</strong> A successful software IP strategy does not rely on a single law. It requires copyrighting the code, patenting the technical innovations, hiding the core logic as trade secrets, and tightly controlling distribution and open-source usage through airtight legal contracts.</p>
                """
            }
        ]
    }
]

html_content = ""
for unit in units:
    html_content += f'<div class="q-unit-section"><h3 class="q-unit-header">{unit["title"]}</h3>'
    for q in unit["questions"]:
        html_content += build_q_block(q["badge_class"], q["badge_text"], q["question"], q["answer"])
    html_content += '</div>'

full_html = get_html_head() + html_content + get_html_tail()

print(full_html)
