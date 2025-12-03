# Generated migration to fix field name typo

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('freddyapp', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='animatronic',
            old_name='decomissioned',
            new_name='decommissioned',
        ),
    ]
