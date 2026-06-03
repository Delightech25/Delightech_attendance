from deepface import DeepFace

from employees.models import Employee


def verify_employee_face(uploaded_image_path):

    employees = Employee.objects.all()

    for employee in employees:

        if not employee.profile_image:

            continue

        try:

            result = DeepFace.verify(

                img1_path=uploaded_image_path,

                img2_path=employee.profile_image.path,

                enforce_detection=False
            )

            if result['verified']:

                return employee

        except Exception as e:

            print(e)

    return None