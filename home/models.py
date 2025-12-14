from django.db import models

# Create your models here.

class Show(models.Model):
    original_file = models.FileField(upload_to='uploads/')
    converted_file = models.FileField(upload_to='converted/', blank=True, null=True)
    file_type = models.CharField(max_length=20)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Conversion Record"
        verbose_name_plural = "Conversion Records"

    def __str__(self):
        return f"{self.original_file.name} → {self.converted_file.name if self.converted_file else 'Pending'}"

    