# Stage 1: Build the application
FROM eclipse-temurin:17-jdk-alpine AS builder
WORKDIR /app
COPY src/Main.java .
COPY quotes.txt .
RUN javac Main.java

# Stage 2: Final runtime image
FROM eclipse-temurin:17-jre-alpine
WORKDIR /app
# Only copy the compiled class file and the data file from the builder
COPY --from=builder /app/Main.class .
COPY --from=builder /app/quotes.txt .
EXPOSE 8000
CMD ["java", "Main"]
