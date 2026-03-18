from daraja.mpesa.core import MpesaClient


def stk_push(phone, amount):

    cl = MpesaClient()

    response = cl.stk_push(
        phone_number=phone,
        amount=amount,
        account_reference="SchoolFees",
        transaction_desc="School Fee Payment"
    )

    return response