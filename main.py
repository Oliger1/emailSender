from mailjet_rest import Client

# API key dhe Secret key që more nga Mailjet
API_KEY = 'xxxx'
API_SECRET = 'xxx'



#  Inicializo klientin
mailjet = Client(auth=(API_KEY, API_SECRET), version='v3.1')

# 📝 HTML me font të personalizuar
html_template = """
<html>
  <body style="font-family: 'Georgia', serif; font-size: 16px; color: #222;">
    <h2>Përshëndetje {{name}},</h2>
    <p>
      Ky email u dërgua automatikisht me Mailjet API dhe ka fontin <strong>Georgia</strong>.
    </p>
    <p style="margin-top: 20px;">
      <i>Oliger AI System</i>
    </p>
  </body>
</html>
"""

# 🎯 Funksioni për të dërguar email
def dergo_email(te_email, emri):
    # Zëvendëso {{name}} me emrin real
    html_content = html_template.replace("{{name}}", emri)

    data = {
        'Messages': [
            {
                "From": {
                    "Email": "emailipunes20@gmail.com",  # vendos emailin tënd të verifikuar te Mailjet
                    "Name": "Oliger AI"
                },
                "To": [
                    {
                        "Email": te_email,
                        "Name": emri
                    }
                ],
                "Subject": f"Përshëndetje {emri}, ja një email me stil!",
                "HTMLPart": html_content
            }
        ]
    }

    # Dërgo emailin përmes API-së
    result = mailjet.send.create(data=data)

    if result.status_code == 200:
        print("✅ Emaili u dërgua me sukses!")
    else:
        print("❌ Diçka nuk shkoi...")
        print("Statusi:", result.status_code)
        print("Përgjigje:", result.json())

# ▶️ Ekzekutimi
if __name__ == "__main__":
    emri = input("Emri i marrësit: ")
    emaili = input("Emaili i marrësit: ")
    dergo_email(emaili, emri)
