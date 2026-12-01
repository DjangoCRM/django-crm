from django.db import models
from django.urls import reverse
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _
from django.contrib.contenttypes.fields import GenericRelation

from common.models import Base1
from crm.models.base_contact import BaseCounterparty


class Company(BaseCounterparty, Base1):
    class Meta:
        verbose_name = _("Company")
        verbose_name_plural = _("Companies")
        unique_together = (('full_name', 'country'),)

    full_name = models.CharField(
        max_length=200,
        null=False,
        blank=False,
        verbose_name=_("Company name")
    )
    alternative_names = models.CharField(
        max_length=100,
        default='',
        blank=True,
        verbose_name=_("Alternative names"),
        help_text=_("Separate them with commas.")
    )
    website = models.CharField(
        max_length=200,
        blank=True,
        default='',
        verbose_name=_("Website")
    )
    # TODO: The 'active' field is not used and can be removed.
    active = models.BooleanField(
        default=True,
        verbose_name=_("Active"),
    )
    phone = models.CharField(
        max_length=100,
        blank=True,
        default='',
        verbose_name=_("Phone")
    )
    city_name = models.CharField(
        max_length=100,
        blank=True,
        default='',
        verbose_name=_("City name")
    )
    city = models.ForeignKey(
        'City',
        blank=True,
        null=True,
        verbose_name=_("City"),
        on_delete=models.SET_NULL
    )
    registration_number = models.CharField(
        max_length=30,
        default='',
        blank=True,
        verbose_name=_("Registration number"),
        help_text=_("Registration number of Company")
    )
    country = models.ForeignKey(
        'Country',
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        verbose_name=_("country"),
        help_text=_("Company Country")
    )
    type = models.ForeignKey(
        'ClientType',
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        verbose_name=_("Type of company")
    )
    industry = models.ManyToManyField(
        'Industry',
        blank=True,
        verbose_name=_("Industry of company")
    )
    logo = models.ImageField(
        blank=True, null=True,
        verbose_name=_("Logo"),
        upload_to='company_logos/%Y/%m/%d/%H%M%S/',
        max_length=250
    )
    files = GenericRelation('common.TheFile')

    def delete(self, *args, **kwargs):
        # Delete avatar file when deleting the user profile
        if self.logo:
            self.logo.delete(save=False)
        super().delete(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('admin:crm_company_change', args=(self.id,))

    @property
    def thumbnail_full_name(self):
        """Returns a thumbnail of the company logo and name."""

        if self.logo:
            try:
                dims = self.logo._get_image_dimensions() or (1, 1)
                width, height = dims[0], dims[1]
                is_wide = width > 2 * height
            except Exception:
                is_wide = False

            if is_wide:
                return format_html(
                    '<div style="display:inline-flex; flex-direction:column; align-items:flex-start; width:fit-content; padding:2px;">'
                    '<img src="{}" style="width:auto;height:20px;" alt="Logo">'
                    '<span style="white-space:nowrap;">{}</span></div>',
                    self.logo.url, self.full_name
                )
            return format_html(
                '<span style="white-space: nowrap;">'
                '<img src="{}" style="vertical-align: middle;'
                'width:20px;height:20px;" alt="Logo">'
                '&nbsp;{}</span>',
                self.logo.url, self.full_name
            )
        return format_html(
            '<span style="white-space: nowrap;">'
            '<i class="material-icons" style="font-size:20px;vertical-align:middle;'
            'border-radius:50%;color:var(--body-quiet-color)"'
            '>business</i>&nbsp;{}</span>',
            self.full_name
        )

    def __str__(self):
        return self.full_name
