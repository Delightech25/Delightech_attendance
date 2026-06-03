from rest_framework import serializers
from .models import Attendance

from .models import FaceAttendance


class FaceAttendanceSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = FaceAttendance

        fields = [ 'image']


class AttendanceSerializer(serializers.ModelSerializer):

    class Meta:

        model = Attendance

        fields = '__all__'