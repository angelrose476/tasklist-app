
from rest_framework import status
from rest_framework.response import Response


def serializer_response(
    serializer,
    success_status=status.HTTP_200_OK
):
    """
    Validate a serializer and return a consistent API response.
    """

    if serializer.is_valid():
        serializer.save()

        return Response(
            serializer.data,
            status=success_status
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
