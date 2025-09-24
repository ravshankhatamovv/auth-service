import grpc
from apps.users.generated import clinic_pb2, clinic_pb2_grpc

def create_doctor_in_clinic(user_id, specialization, clinic_name, full_name):
    channel = grpc.insecure_channel("clinic_grpc:50051")
  # container nomi
    stub = clinic_pb2_grpc.ClinicServiceStub(channel)

    request = clinic_pb2.CreateDoctorRequest(  
        user_id=user_id,
        specialization=specialization,
        clinic_name=clinic_name,
        full_name=full_name,
    )

    response = stub.CreateDoctor(request)
    return response