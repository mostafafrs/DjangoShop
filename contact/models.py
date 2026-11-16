from django.db import models

class ContactMessage(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    message = models.TextField()
    reply = models.TextField(blank=True, null=True, verbose_name='پاسخ ادمین')
    is_read = models.BooleanField(default=False, verbose_name='خوانده شده؟')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'ارتباط با ما'
        verbose_name_plural = 'ارتباط ها'
