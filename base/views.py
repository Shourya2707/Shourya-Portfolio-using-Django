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
        'college_name': 'Lovely Professional University',
        'branch': 'Computer Science and Engineering',
        'semester': '6th Semester',
        'placed': True,
        'projects': [
            {
                'number': 'Project_01 / Feb 2026',
                'title': 'Real-Time OS Security Event Logger',
                'description': 'A comprehensive system capturing and analyzing OS-level security events in real time, built for threat detection and forensic analysis.',
                'stack': ['Python', 'SQLite3', 'Matplotlib', 'PyYAML'],
            },
            {
                'number': 'Project_02 / Sept 2025',
                'title': 'AI-Powered Book Summarizer',
                'description': 'A full-stack web app that generates concise, structured book summaries from multiple sources using Google Gemini.',
                'stack': ['Flask', 'BeautifulSoup', 'Gemini', 'Bootstrap'],
            },
        ],
    }
    return render(request, 'base/home.html', context)


def about(request):
    context = {
        'college_name': 'Lovely Professional University',
        'branch': 'Computer Science and Engineering',
        'semester': '6th Semester',
    }
    return render(request, 'base/about.html', context)
