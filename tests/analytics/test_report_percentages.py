"""
Tests for the percentages shown in the analytics reports.

The clock is fixed at 15 December 2025. Expected values are worked out by hand.
"""
from datetime import date
from datetime import datetime
from datetime import timezone
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import tag
from django.urls import reverse

from common.models import Department
from crm.models import ClosingReason
from crm.models import Country
from crm.models import Deal
from crm.models import LeadSource
from crm.models import Request
from tests.base_test_classes import BaseTestCase

NOW = datetime(2025, 12, 15, 12, tzinfo=timezone.utc)
THIS_YEAR = date(2025, 11, 3)
EARLIER = date(2023, 11, 3)


@tag('Analytics')
class TestReportPercentages(BaseTestCase):

    def setUp(self):
        print(" Run Test Method:", self._testMethodName)
        self.department = Department.objects.first()
        self.user = get_user_model().objects.filter(is_superuser=True).first()
        self.client.force_login(self.user)
        patcher = patch('analytics.site.anlmodeladmin.now', return_value=NOW)
        patcher.start()
        self.addCleanup(patcher.stop)

    def get_report(self, name, **params):
        response = self.client.get(
            reverse(f'site:analytics_{name}_changelist'), params, follow=True
        )
        self.assertEqual(response.status_code, 200)
        return response

    def create_requests(self, number, day, **kwargs):
        return [
            Request.objects.create(
                request_for='Test request', first_name='Test',
                department=self.department, receipt_date=day,
                creation_date=datetime(
                    day.year, day.month, day.day, 12, tzinfo=timezone.utc
                ),
                **kwargs
            ) for _ in range(number)
        ]

    def create_deal(self, ticket, reason):
        return Deal.objects.create(
            name='Test deal', ticket=ticket, department=self.department,
            owner=self.user, next_step='Test', next_step_date=NOW.date(),
            closing_reason=reason, active=False, relevant=True
        )

    def test_lead_source_shares(self):
        """Last year: 3, 1 and 1 of 5. All time: 3, 6 and 1 of 10."""
        first, second = LeadSource.objects.filter(
            department=self.department
        ).order_by('id')[:2]
        self.create_requests(3, THIS_YEAR, lead_source=first)
        self.create_requests(1, THIS_YEAR, lead_source=second)
        self.create_requests(1, THIS_YEAR)
        self.create_requests(5, EARLIER, lead_source=second)

        response = self.get_report('leadsourcestat')

        # Sorted by requests in the last year, "Not specified" is the last row.
        rows = response.context_data['data_tables'][0]['body']
        self.assertEqual(rows[0], (first.name, '3 (60%)', '3 (30%)'))
        self.assertEqual(rows[1], (second.name, '1 (20%)', '6 (60%)'))
        self.assertEqual(rows[-1][1:], ('1 (20%)', '1 (10%)'))

    def test_closing_reason_shares(self):
        """3 and 1 of 4 closed deals."""
        first, second = ClosingReason.objects.order_by('id')[:2]
        for i in range(3):
            self.create_deal(f'first-{i}', first)
        self.create_deal('second', second)

        response = self.get_report('closingreasonstat')

        self.assertEqual(
            [
                (reason.pk, reason.total, reason.pers)
                for reason in response.context_data['summary']['total']
            ],
            [(first.pk, 3, 75), (second.pk, 1, 25)]
        )
        self.assertContains(response, '3 (75%)')
        self.assertContains(response, '1 (25%)')

    def get_country_rows(self):
        response = self.get_report(
            'requeststat', department=self.department.pk
        )
        return response.context_data['data_tables'][0]['body']

    def test_country_conversion(self):
        """1 won of 3 requests in the last year, 2 won of 6 for all time."""
        Department.objects.update(works_globally=True)
        country = Country.objects.first()
        reason = ClosingReason.objects.filter(success_reason=True).first()
        for day in (THIS_YEAR, EARLIER):
            request = self.create_requests(3, day, country=country)[0]
            request.deal = self.create_deal(str(day), reason)
            request.save()

        self.assertEqual(
            self.get_country_rows(),
            [(
                country.name,
                '3 (conversion 33.33%)',
                '6 (conversion 33.33%)'
            )]
        )

    def test_country_without_requests_in_last_year(self):
        """Failed on PostgreSQL only, with "division by zero"."""
        Department.objects.update(works_globally=True)
        country = Country.objects.first()
        self.create_requests(1, EARLIER, country=country)

        self.assertEqual(
            self.get_country_rows(),
            [(country.name, '0 (conversion 0%)', '1 (conversion 0.0%)')]
        )
