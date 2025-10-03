# django imports
from django.shortcuts import render
from django.views import View
from django.db.models import Q


# local imports
from . import models


class MenuView(View):
    def get(self, request):
        items = models.Item.objects.all()
        item_categories = {}
        for item in items:
            if item.category.title not in item_categories.keys():
                item_categories[item.category.title] = []
            item_categories[item.category.title].append(item)
        print(item_categories)
        on_sales = items.filter(~Q(discount=0)).order_by('category')
        return render(request, 'menu/menu.html', {'item_categories': item_categories, 'on_sales': self.groupe_queryset(on_sales, 6)})

    def groupe_queryset(self, queryset, size):
        grouped = []
        counter = 0
        for item in queryset:
            if counter % size == 0:
                grouped.append([item,])
            else:
                grouped[-1].append(item)
            counter += 1
        return grouped
