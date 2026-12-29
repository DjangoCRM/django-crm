"""
Tests for the figures shown in the analytics reports.

The clock is fixed at 15 December 2025, so the twelve monthly bars always run
from January 2025 to December 2025. Expected values are worked out by hand.
"""
import re
from datetime import date
from datetime import datetime
from datetime import timezone
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import tag
from django.urls import reverse

from common.models import Department
from crm.models import ClosingReason
from crm.models import Currency
from crm.models import Deal
from crm.models import Lead
from crm.models import LeadSource
from crm.models import Payment
from crm.models import Request
from tests.base_test_classes import BaseTestCase

NOW = datetime(2025, 12, 15, 12, tzinfo=timezone.utc)


class ReportTestCase(BaseTestCase):

    def setUp(self):
        print(" Run Test Method:", self._testMethodName)
        self.department = Department.objects.first()
        self.user = get_user_model().objects.filter(is_superuser=True).first()
        self.client.force_login(self.user)
        for target in (
                'analytics.site.anlmodeladmin.now',
                'common.utils.helpers.now'
        ):
            patcher = patch(target, return_value=NOW)
            patcher.start()
            self.addCleanup(patcher.stop)

    def get_report(self, name):
        response = self.client.get(
            reverse(f'site:analytics_{name}_changelist'), follow=True
        )
        self.assertEqual(response.status_code, 200)
        return response

    def get_bars(self, response):
        """Return the rendered (height, value) pairs of each chart."""
        bars = re.findall(
            r'class="bar" style="height:(\d+)%">\s*'
            r'<div class="bar-tooltip">\s*(\d+)\s*</div>',
            response.content.decode()
        )
        bars = [(int(height), int(value)) for height, value in bars]
        charts = [bars[i:i + 12] for i in range(0, len(bars), 12)]
        self.assertTrue(all(len(chart) == 12 for chart in charts))
        return charts

    def create_request(self, day, **kwargs):
        return Request.objects.create(
            request_for='Test request', first_name='Test',
            department=self.department, receipt_date=day,
            creation_date=datetime(
                day.year, day.month, day.day, 12, tzinfo=timezone.utc
            ),
            **kwargs
        )

    def create_deal(self, ticket, **kwargs):
        return Deal.objects.create(
            name='Test deal', ticket=ticket, department=self.department,
            owner=self.user, next_step='Test', next_step_date=NOW.date(),
            **kwargs
        )


@tag('Analytics')
class TestLeadSourceStat(ReportTestCase):

    def get_not_specified_row(self):
        response = self.get_report('leadsourcestat')
        rows = response.context_data['data_tables'][0]['body']
        return tuple(str(value) for value in rows[-1])

    def test_no_requests_in_last_year(self):
        """The report opens when every request is older than a year."""
        source = LeadSource.objects.filter(department=self.department).first()
        self.create_request(date(2023, 11, 3), lead_source=source)
        self.create_request(date(2023, 11, 3))

        self.assertEqual(
            self.get_not_specified_row(),
            ('Not specified', '0 (0%)', '1 (50%)')
        )

    def test_year_share_uses_year_total(self):
        """1 of 4 requests in the last year, 4 of 8 for all time."""
        source = LeadSource.objects.filter(department=self.department).first()
        for _ in range(3):
            self.create_request(date(2025, 11, 3), lead_source=source)
        self.create_request(date(2025, 11, 3))
        self.create_request(date(2023, 11, 3), lead_source=source)
        for _ in range(3):
            self.create_request(date(2023, 11, 3))

        self.assertEqual(
            self.get_not_specified_row(),
            ('Not specified', '1 (25%)', '4 (50%)')
        )


@tag('Analytics')
class TestIncomeStat(ReportTestCase):

    def test_yearly_income_covers_twelve_whole_months(self):
        """
        Each bar of the yearly chart is the income of the twelve calendar
        months ending with that month, first and last days included.
        """
        currency = Currency.objects.first()
        Currency.objects.filter(pk=currency.pk).update(
            rate_to_marketing_currency=1, rate_to_state_currency=1
        )
        lead = Lead.objects.create(
            first_name='Test', department=self.department
        )
        deal = self.create_deal('income', currency=currency, lead=lead)
        for day, amount in (
                (date(2024, 12, 31), 1000),
                (date(2025, 1, 1), 100),
                (date(2025, 1, 2), 10),
                (date(2025, 12, 1), 1),
        ):
            Payment.objects.create(
                deal=deal, amount=amount, currency=currency,
                payment_date=day, status=Payment.RECEIVED
            )

        monthly, _, yearly = self.get_bars(self.get_report('incomestat'))

        self.assertEqual(
            [value for _, value in monthly], [110] + [0] * 10 + [1]
        )
        # January to November still include 31 December 2024: 1000 + 110.
        # December covers 2025 only: 100 + 10 + 1.
        self.assertEqual(
            [value for _, value in yearly], [1110] * 11 + [111]
        )


@tag('Analytics')
class TestConversionStat(ReportTestCase):

    def create_requests(self, day, won, lost, subsequent):
        reason = ClosingReason.objects.filter(success_reason=True).first()
        for i in range(won + lost):
            request = self.create_request(day, subsequent=subsequent)
            if i < won:
                request.deal = self.create_deal(
                    f'{day:%m}-{subsequent}-{i}', request=request,
                    closing_reason=reason, active=False
                )
                request.save()

    def test_both_charts_share_a_scale_that_fits_them(self):
        """Equal values have equal heights, and no bar is over 100%."""
        # October: 1 of 2 primary, 1 of 4 in total
        self.create_requests(date(2025, 10, 6), 1, 1, False)
        self.create_requests(date(2025, 10, 6), 0, 2, True)
        # November: 1 of 1 primary, 1 of 2 in total
        self.create_requests(date(2025, 11, 6), 1, 0, False)
        self.create_requests(date(2025, 11, 6), 0, 1, True)

        total, primary = self.get_bars(self.get_report('conversionstat'))

        # Empty months are drawn with a height of 2%.
        self.assertEqual(
            total, [(2, 0)] * 9 + [(25, 25), (50, 50), (2, 0)]
        )
        self.assertEqual(
            primary, [(2, 0)] * 9 + [(50, 50), (100, 100), (2, 0)]
        )

    def test_primary_chart_is_lower_when_its_conversion_is(self):
        """The shared scale also fits a higher overall conversion."""
        # November: 1 of 4 primary, 3 of 6 in total
        self.create_requests(date(2025, 11, 6), 1, 3, False)
        self.create_requests(date(2025, 11, 6), 2, 0, True)

        total, primary = self.get_bars(self.get_report('conversionstat'))

        self.assertEqual(total, [(2, 0)] * 10 + [(100, 50), (2, 0)])
        self.assertEqual(primary, [(2, 0)] * 10 + [(50, 25), (2, 0)])
