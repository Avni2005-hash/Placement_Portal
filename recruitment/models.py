from django.db import models

class RecruitmentDrive(models.Model):
    company_name = models.CharField(max_length=100)
    job_role = models.CharField(max_length=100)
    package = models.FloatField()
    drive_date = models.DateField()

    def __str__(self):
        return self.company_name