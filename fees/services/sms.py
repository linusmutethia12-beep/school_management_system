from exams.sms import send_sms


def send_fee_reminder(student, balance):

    message = f"""
Dear Parent,

Your child {student.name} has a balance of KES {balance}.

Please clear the balance.

Thank you.
"""

    send_sms(student.parent_phone, message)