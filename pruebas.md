```mermaid
sequenceDiagram
    autonumber
    participant App as 📱 Agente Android
    participant API as 🛡️ Backend (FastAPI)
    participant Redis as ⚡ Redis
    participant DB as 🗄️ PostgreSQL
    participant S3 as 📼 MinIO

    Note over App, API: FASE 1: Identificación & Desafío

    App->>App: Escaneo OCR (Bultos 1..N)
    App->>API: POST /auth/nonce {device_id, shipment_id}
    API->>Redis: SETEX nonce:{device_id} 1800 "XYZ123"
    API-->>App: 200 OK {nonce: "XYZ123"}

    Note over App: FASE 2: Captura & Lacre
    App->>App: Grabar Video (Paralaje)
    App->>App: Calcular Hash(Video + Telemetría + Nonce)
    App->>App: Firmar Payload con Keystore

    Note over App, API: FASE 3: Sincronización (Juicio)

    App->>S3: PUT /video.mp4 (Upload directo o vía API)
    S3-->>App: 201 Created

    App->>API: POST /audit/sync {payload_firmado}
    
    rect rgb(240, 240, 240)
        Note right of API: Validación de Seguridad
        API->>Redis: GETDEL nonce:{device_id}
        alt Nonce Inválido o Inexistente
            API-->>App: 403 Forbidden (Replay Attack)
        else Nonce OK
            API->>API: Verificar Firma Criptográfica
            alt Firma Inválida
                API-->>App: 403 Forbidden (Integrity Fail)
            else Firma OK
                API->>API: Analizar Heurística (Trust Context)
                alt GPS Lejos o Hardware Inseguro
                    API->>DB: INSERT audit_events (suspicion_score=HIGH)
                    API->>DB: UPDATE shipments SET status='LOCKED_SUSPICIOUS'
                    API-->>App: 200 OK {status: "SUSPICIOUS"}
                else Todo OK
                    API->>DB: INSERT audit_events (suspicion_score=LOW)
                    API->>DB: UPDATE shipments SET status='DELIVERED'
                    API-->>App: 200 OK {status: "DELIVERED"}
                end
            end
        end
    end
```
