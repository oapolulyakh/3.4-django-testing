import pytest
from model_bakery import baker
from students.models import Course, Student
from rest_framework.test import APIClient


@pytest.fixture
def course_factory():
    def factory(*args, **kwargs):
        return baker.make(Course, *args, **kwargs)

    return factory


@pytest.fixture
def student_factory(*args, **kwargs):
    def factory(*args, **kwargs):
        return baker.make(Student, *args, **kwargs)

    return factory


@pytest.fixture
def client():
    return APIClient()

@pytest.mark.django_db
def test_get_courses(course_factory, student_factory, client):
    courses = course_factory(_quantity=10)
    response = client.get('/api/v1/courses/', data={'id': courses[0].id} )

    data = response.json()
    assert response.status_code == 200
    assert data[0].get('name') == courses[0].name


@pytest.mark.django_db
def test_get_courses_list(course_factory, student_factory, client):
    courses = course_factory(_quantity=10)
    response = client.get('/api/v1/courses/')
    data = response.json()

    assert response.status_code == 200
    for i, course in enumerate(data):
        assert course.get('name') == courses[i].name

@pytest.mark.django_db
def test_get_courses_filter_id(course_factory, student_factory, client):
    courses = course_factory(_quantity=20)
    target_course = courses[5]

    response = client.get(f'/api/v1/courses/?id={target_course.id}')
    data = response.json()

    assert response.status_code == 200
    assert data[0].get('name') == target_course.name
    assert len(data) == 1

@pytest.mark.django_db
def test_get_courses_filter_name(course_factory, student_factory, client):
    course1 = course_factory(name='Maths')
    course2 = course_factory(name='Maths')
    course3 = course_factory(name='English')
    target_name = 'Maths'

    response = client.get(f'/api/v1/courses/?name={target_name}')
    data = response.json()

    assert response.status_code == 200
    assert len(data) == 2
    for i, course in enumerate(data):
        assert course.get('name') == target_name

@pytest.mark.django_db
def test_post_course(client):
    courses_count = Course.objects.count()
    data = {
        'name': 'English',
    }

    response = client.post('/api/v1/courses/', data=data)

    assert response.status_code == 201
    assert Course.objects.count() == courses_count + 1

@pytest.mark.django_db
def test_patch_course(client, course_factory):
    course = course_factory(name='Maths')
    courses_count = Course.objects.count()
    data = {
        'name': 'Algebra',
    }
    response = client.put(f'/api/v1/courses/{course.id}/', data=data)
    data_api = response.json()

    assert response.status_code == 200
    assert Course.objects.count() == courses_count
    assert data_api.get('name') == data.get('name')

@pytest.mark.django_db
def test_delete_course(client, course_factory):
    course = course_factory(name='Maths')
    courses_count = Course.objects.count()

    response = client.delete(f'/api/v1/courses/{course.id}/')

    assert response.status_code == 204
    assert Course.objects.count() == courses_count-1

    





