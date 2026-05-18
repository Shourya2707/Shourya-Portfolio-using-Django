from django.shortcuts import render


def home(request):
    context = {
        'student_name': 'Shourya Thakur',
        'course_name': 'B.Tech Computer Science and Engineering',
        'skills': [
            'Python',
            'C++',
            'Java',
            'Django',
            'Flask',
            'MySQL',
            'Git',
            'Linux',
        ],
        'placed': True,
    }
    return render(request, 'base/home.html', context)


def about(request):
    context = {
        'college_name': 'Lovely Professional University',
        'branch': 'Computer Science and Engineering',
        'semester': '6th Semester',
    }
    return render(request, 'base/about.html', context)
