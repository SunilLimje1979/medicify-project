import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('medicify_project', '0052_tbldoctorbrandprofile_tbldoctorbannertemplate_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='tbldoctorbrandprofile',
            name='social_credentials',
            field=models.JSONField(blank=True, default=dict, null=True),
        ),
        migrations.AddField(
            model_name='tbldoctorgeneratedsocialpost',
            name='publish_ids',
            field=models.JSONField(blank=True, default=dict, null=True),
        ),
        migrations.CreateModel(
            name='TblDoctorCardLead',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('lead_type', models.CharField(db_index=True, max_length=20)),
                ('name', models.CharField(max_length=100)),
                ('phone', models.CharField(blank=True, max_length=20, null=True)),
                ('email', models.CharField(blank=True, max_length=255, null=True)),
                ('message', models.TextField(blank=True, null=True)),
                ('rating', models.IntegerField(blank=True, null=True)),
                ('priority', models.CharField(blank=True, max_length=20, null=True)),
                ('whatsapp_draft', models.TextField(blank=True, null=True)),
                ('email_draft', models.TextField(blank=True, null=True)),
                ('appointment_id', models.IntegerField(blank=True, null=True)),
                ('appointment_date', models.CharField(blank=True, max_length=10, null=True)),
                ('appointment_slot', models.CharField(blank=True, max_length=50, null=True)),
                ('meeting_mode', models.CharField(blank=True, max_length=20, null=True)),
                ('createdon', models.BigIntegerField(blank=True, null=True)),
                ('isdeleted', models.IntegerField(default=0)),
                ('profile', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='card_leads', to='medicify_project.tbldoctorbrandprofile', to_field='udid')),
            ],
            options={
                'db_table': 'tbl_doctor_card_lead',
            },
        ),
    ]
