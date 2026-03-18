# students/context_processors.py

def school_info(request):
    return {
        'school_name': 'My Awesome School',
        'school_address': '123 Main St',
    }