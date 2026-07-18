# Pinned base image. Replace the placeholder digest with the official
# python:3.10.11 digest for your environment before building.
# To get the official digest locally run:
#   docker pull python:3.10.11
#   docker inspect --format='{{index .RepoDigests 0}}' python:3.10.11
FROM python:3.10.11

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Ensure verifier directories exist and are writable inside the image.
RUN mkdir -p /verifier /app/verifier /tests/verifier && \
	chmod -R 777 /verifier /app/verifier /tests/verifier

# Copy inputs and tests into the image build context
COPY access.log /app/access.log
COPY tests /tests
