CREATE TABLE sensor_readings (
    time        TIMESTAMPTZ       NOT NULL,
    device_id   TEXT              NOT NULL,
    voltage     FLOAT             NOT NULL,
    current     FLOAT             NOT NULL,
    value       FLOAT             NOT NULL
);

SELECT create_hypertable('sensor_readings', 'time');
