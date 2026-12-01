from django.contrib.auth import get_user_model
from django.test import tag
from django.urls import reverse

from common.models import Department
from crm.models import CrmEmail
from crm.models import Lead
from crm.models import Request
from crm.utils.create_email_request import create_email_request
from tests.base_test_classes import BaseTestCase
from tests.crm.test_deal import get_contact_request
from tests.crm.test_deal import get_test_deal
from tests.crm.test_request_methods import populate_db

# python manage.py test tests.crm.test_escape_counterparty_names --keepdb

PAYLOAD = '<svg/onload=alert(document.domain)>'
ESCAPED = '&lt;svg/onload=alert(document.domain)&gt;'


@tag('TestCase')
class TestEscapeCounterpartyNames(BaseTestCase):
    """Names that come from inbound email (or forms) must be HTML-escaped
    in the Request, Lead and Deal change lists."""

    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        populate_db(cls)
        cls.department = Department.objects.get(name='Global sales')
        cls.contact_request = get_contact_request()
        cls.co_owner = None
        cls.superuser = get_user_model().objects.create_superuser(
            'escape-test-admin', 'escape-admin@example.com', 'x'
        )

    def setUp(self):
        print("Run Test Method:", self._testMethodName)
        self.client.force_login(self.superuser)

    def test_thumbnail_full_name_is_escaped(self):
        lead = Lead(first_name=PAYLOAD)
        html = str(lead.thumbnail_full_name)
        self.assertNotIn(PAYLOAD, html)
        self.assertIn(ESCAPED, html)

    def test_email_request_sender_name_is_escaped_in_lists(self):
        eml = CrmEmail.objects.create(
            to='sale@crm.com',
            from_field=f'"{PAYLOAD}" <buyer@evil.example>',
            subject='Request for quotation',
            content='',
            incoming=True,
            inquiry=True,
            department=self.department,
            owner=self.owner,
            is_html=False
        )
        create_email_request(eml, eml.from_field)
        req = Request.objects.get(email='buyer@evil.example')
        self.assertEqual(req.first_name, PAYLOAD)

        lead = Lead.objects.create(
            first_name=PAYLOAD, email='buyer@evil.example',
            owner=self.owner, department=self.department
        )
        req.lead = lead
        req.save()
        deal = get_test_deal(self)
        deal.lead, deal.contact, deal.company = lead, None, None
        deal.save()

        for name in ('crm_request_changelist', 'crm_lead_changelist',
                     'crm_deal_changelist'):
            response = self.client.get(reverse(f'site:{name}'), follow=True)
            self.assertEqual(response.status_code, 200, name)
            self.assertNotContains(response, PAYLOAD, msg_prefix=name)
            self.assertContains(response, ESCAPED, msg_prefix=name)
