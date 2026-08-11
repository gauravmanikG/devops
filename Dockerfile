FROM eclipse-temurin:17
RUN curl -L -o sbt-1.10.0.tgz https://github.com/sbt/sbt/releases/download/v1.10.0/sbt-1.10.0.tgz && \
    tar -xf sbt-1.10.0.tgz -C /opt && \
    ln -s /opt/sbt/bin/sbt /usr/local/bin/sbt
WORKDIR /app
CMD ["sbt", "run"]
