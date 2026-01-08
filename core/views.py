from django.shortcuts import render
from django.core.paginator import Paginator
import pandas as pd
import os
from django.conf import settings

def quote_list(request):
    excel_path = os.path.join(settings.BASE_DIR, 'quotes.xlsx')
    
    if os.path.exists(excel_path):
        df = pd.read_excel(excel_path)
        quotes = df.to_dict('records')
    else:
        quotes = []
    
    # Pagination - 10 quotes per page
    paginator = Paginator(quotes, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
        
    return render(request, 'core/index.html', {'page_obj': page_obj})
