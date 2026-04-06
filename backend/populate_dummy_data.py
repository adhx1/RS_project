import os
import django
import sys

# Setup Django environment
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from jobs.models import Job

def populate_jobs():
    jobs_data = [
        {
            'title': 'Junior Python Developer',
            'skills_required': 'Python, Django, MySQL, Git',
            'location': 'New York',
            'experience': 1,
            'salary': 75000,
            'description': 'Entry level role for Python enthusiasts.'
        },
        {
            'title': 'Senior React Developer',
            'skills_required': 'React, JavaScript, HTML, CSS, Redux',
            'location': 'San Francisco',
            'experience': 5,
            'salary': 150000,
            'description': 'Join our high-performance team as a lead frontend dev.'
        },
        {
            'title': 'Full Stack Engineer',
            'skills_required': 'Python, React, Django, MySQL, Docker, AWS',
            'location': 'Remote',
            'experience': 3,
            'salary': 120000,
            'description': 'Build scalable applications from end to end.'
        },
        {
            'title': 'Data Scientist',
            'skills_required': 'Python, Machine Learning, Data Science, Pandas, SQL',
            'location': 'Boston',
            'experience': 2,
            'salary': 130000,
            'description': 'Analyze large datasets and build predictive models.'
        },
        {
            'title': 'Frontend Intern',
            'skills_required': 'HTML, CSS, JavaScript, React',
            'location': 'Austin',
            'experience': 0,
            'salary': 50000,
            'description': 'Kickstart your career with our internship program.'
        },
        {
            'title': 'Backend Specialist',
            'skills_required': 'Django, Python, PostgreSQL, Redis',
            'location': 'Seattle',
            'experience': 4,
            'salary': 140000,
            'description': 'Optimize backend performance and database queries.'
        },
        {
            'title': 'Cloud Architect',
            'skills_required': 'AWS, Docker, Kubernetes, Terraform',
            'location': 'Remote',
            'experience': 7,
            'salary': 180000,
            'description': 'Design and manage our cloud infrastructure.'
        },
        {
            'title': 'UX Engineer',
            'skills_required': 'React, CSS, Figma, HTML',
            'location': 'Chicago',
            'experience': 2,
            'salary': 95000,
            'description': 'Bridging the gap between design and development.'
        }
    ]

    print("Populating jobs...")
    for job_info in jobs_data:
        Job.objects.get_or_create(
            title=job_info['title'],
            defaults={
                'skills_required': job_info['skills_required'],
                'location': job_info['location'],
                'experience': job_info['experience'],
                'salary': job_info['salary'],
                'description': job_info['description']
            }
        )
    print(f"Successfully added {len(jobs_data)} jobs.")

if __name__ == '__main__':
    populate_jobs()
