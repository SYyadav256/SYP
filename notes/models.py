from django.db import models

class Note(models.Model):
    title = models.CharField(max_length=200, db_index=True)
    content = models.TextField()
    image = models.ImageField(upload_to='notes_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

        
    def __str__(self):
        return self.title
