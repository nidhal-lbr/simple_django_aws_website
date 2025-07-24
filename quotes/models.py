from django.db import models

class Quote(models.Model):
    text = models.TextField(help_text="The quote text")
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.text[:50]}..." if len(self.text) > 50 else self.text
    
    class Meta:
        ordering = ['-submitted_at']  # Show newest quotes first

