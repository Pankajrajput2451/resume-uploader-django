from django.db import models
STATE_CHOICE = (
    ('AP', 'Andhra Pradesh'),
    ('AR', 'Arunachal Pradesh'),
    ('AS', 'Assam'),
    ('BR', 'Bihar'),
    ('CG', 'Chhattisgarh'),
    ('GA', 'Goa'),
    ('GJ', 'Gujarat'),
    ('HR', 'Haryana'),
    ('HP', 'Himachal Pradesh'),
    ('JH', 'Jharkhand'),
    ('KA', 'Karnataka'),
    ('KL', 'Kerala'),
    ('MP', 'Madhya Pradesh'),
    ('MH', 'Maharashtra'),
    ('MN', 'Manipur'),
    ('ML', 'Meghalaya'),
    ('MZ', 'Mizoram'),
    ('NL', 'Nagaland'),
    ('OD', 'Odisha'),
    ('PB', 'Punjab'),
    ('RJ', 'Rajasthan'),
    ('SK', 'Sikkim'),
    ('TN', 'Tamil Nadu'),
    ('TS', 'Telangana'),
    ('TR', 'Tripura'),
    ('UP', 'Uttar Pradesh'),
    ('UK', 'Uttarakhand'),
    ('WB', 'West Bengal'),)

class Resume(models.Model):
    name = models.CharField(max_length=100)
    dob = models.DateField()

    gender = models.CharField(max_length=20)
    locality = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    pin = models.PositiveIntegerField()

    state = models.CharField(
        choices=STATE_CHOICE,
        max_length=50
    )

    mobile = models.PositiveIntegerField()
    email = models.EmailField()
    job_city = models.TextField(max_length=50)

    profile_image = models.ImageField(
        upload_to='profileimg/',
        blank=True,
        null=True
    )

    my_file = models.FileField(
        upload_to='doc/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name



