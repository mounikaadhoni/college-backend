from django.db  import models

# Patha Contact Form Table
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name

# Kotha Chatbot Flow Table
class ChatbotFlow(models.Model):
    bot_id = models.CharField(max_length=100, blank=True, null=True)
    flow_data = models.TextField()  # Questions & flow keywords dinlo store avtayi
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Bot Flow - {self.bot_id if self.bot_id else 'Default'}"