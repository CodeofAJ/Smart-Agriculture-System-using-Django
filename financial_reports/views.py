from django.shortcuts import render


from decimal import Decimal

from django.db.models import Sum, F, ExpressionWrapper, DecimalField
from django.utils import timezone
from django.views.generic import TemplateView

from crops.models import Crop
from crops.views import AdminRequiredMixin
from farm_records.models import Harvest, Expense


class FinancialReportView(AdminRequiredMixin, TemplateView):
    template_name = 'financial_reports/report.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        today = timezone.localdate()

        # ----------------------------------
        # 1. Read filter parameters
        # ----------------------------------
        period = self.request.GET.get('period', 'this_month')
        selected_crop = self.request.GET.get('crop', '')

        if period not in ['this_month', 'this_year', 'all_time']:
            period = 'this_month'

        # ----------------------------------
        # 2. Determine date range
        # ----------------------------------
        if period == 'this_month':
            start_date = today.replace(day=1)

        elif period == 'this_year':
            start_date = today.replace(month=1, day=1)

        else:
            start_date = None

        # ----------------------------------
        # 3. Prepare base querysets
        # ----------------------------------
        harvests = Harvest.objects.all()
        expenses = Expense.objects.all()

        # ----------------------------------
        # 4. Apply date filters
        # ----------------------------------
        if start_date:
            harvests = harvests.filter(
                harvest_date__range=(start_date, today)
            )
            expenses = expenses.filter(
                expense_date__range=(start_date, today)
            )
        else:
            harvests = harvests.filter(harvest_date__lte=today)
            expenses = expenses.filter(expense_date__lte=today)

        # ----------------------------------
        # 5. Apply crop filter
        # ----------------------------------
        if selected_crop.isdigit():
            harvests = harvests.filter(crop_id=selected_crop)
            expenses = expenses.filter(crop_id=selected_crop)

        # ----------------------------------
        # 6. Calculate harvest revenue
        # ----------------------------------
        revenue_expression = ExpressionWrapper(
            F('quantity') * F('selling_price'),
            output_field=DecimalField(
                max_digits=22,
                decimal_places=2
            )
        )

        revenue_data = harvests.aggregate(
            total_revenue=Sum(
                revenue_expression,
                default=Decimal('0.00')
            )
        )

        total_revenue = revenue_data['total_revenue']

        # ----------------------------------
        # 7. Calculate total expenses
        # ----------------------------------
        expense_data = expenses.aggregate(
            total_expenses=Sum(
                'amount',
                default=Decimal('0.00')
            )
        )

        total_expenses = expense_data['total_expenses']

        # ----------------------------------
        # 8. Calculate net profit
        # ----------------------------------
        net_profit = total_revenue - total_expenses

        # ----------------------------------
        # 9. Calculate profit margin
        # ----------------------------------
        if total_revenue > 0:
            profit_margin = (
                net_profit / total_revenue * Decimal('100')
            ).quantize(Decimal('0.01'))
        else:
            profit_margin = Decimal('0.00')

        # ----------------------------------
        # 10. Send data to template
        # ----------------------------------
        context.update({
            'period': period,
            'selected_crop': selected_crop,
            'crops': Crop.objects.all().order_by('name'),

            'total_revenue': total_revenue,
            'total_expenses': total_expenses,
            'net_profit': net_profit,
            'profit_margin': profit_margin,

            'harvest_count': harvests.count(),
            'expense_count': expenses.count(),
        })

        return context
