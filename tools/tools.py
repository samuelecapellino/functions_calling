from datetime import datetime
from typing import Dict, List, Optional

class CourseInfoTool:
    def __init__(self):
        # Chiavi del dizionario corrette per il settore Cloud IT (corrette rispetto alle vecchie 'cucina_base', ecc.)
        self.courses = {
            "cloud_fundamentals": {
                "name": "Cloud Fundamentals & Cloud Core",
                "description": "Corso intensivo sui concetti base del cloud computing e architettura Nexis",
                "duration": "4 settimane",
                "price": 299.99
            },
            "advanced_cloud_architecture": {
                "name": "Advanced Cloud Architecture & Security",
                "description": "Tecniche avanzate di progettazione infrastrutturale e cybersecurity nel cloud",
                "duration": "6 settimane",
                "price": 399.99
            },
            "hybrid_multi_cloud": {
                "name": "Hybrid & Multi-Cloud Solutions",
                "description": "Integrazione e gestione di ambienti cloud ibridi e multi-provider",
                "duration": "5 settimane",
                "price": 349.99
            },
            "devops_cloud_automation": {
                "name": "DevOps & Cloud Automation Master",
                "description": "Tecniche professionali per CI/CD, Infrastructure as Code e automazione",
                "duration": "3 settimane",
                "price": 279.99
            },
            "big_data_ai_cloud": {
                "name": "Big Data & AI Cloud Integration",
                "description": "Analisi dei dati su larga scala e implementazione di modelli AI in ambiente Nexis",
                "duration": "4 settimane",
                "price": 329.99
            }
        }

    def get_info(self, course_name: str) -> str:
        # Pulisce la stringa mantenendo la corrispondenza con le chiavi del dizionario
        clean_key = course_name.lower().strip().replace(" ", "_").replace("&", "").replace("__", "_")
        
        # Cerca corrispondenza diretta o parziale
        course = self.courses.get(clean_key)
        
        if not course:
            # Ricerca flessibile se l'input dell'utente è parziale
            for key, val in self.courses.items():
                if key in clean_key or clean_key in key:
                    course = val
                    break

        if not course:
            context = [c["name"] for c in self.courses.values()]
            return f"Servizio o workshop non trovato. Ecco le soluzioni disponibili in Nexis Cloud: {context}"
            
        return (f"Soluzione/Workshop: {course['name']}\n"
                f"Descrizione: {course['description']}\n"
                f"Durata modulo: {course['duration']}\n"
                f"Prezzo listino: €{course['price']}")


class ScheduleTool:
    def __init__(self):
        # Date aggiornate al 2026 per coerenza con il system message
        self.classes = [
            {
                "course_name": "Cloud Fundamentals & Cloud Core",
                "start_date": "2026-09-15",
                "end_date": "2026-10-15",
                "spots_available": 12
            },
            {
                "course_name": "Advanced Cloud Architecture & Security",
                "start_date": "2026-09-01",
                "end_date": "2026-10-15",
                "spots_available": 8
            },
            {
                "course_name": "Hybrid & Multi-Cloud Solutions",
                "start_date": "2026-09-20",
                "end_date": "2026-10-25",
                "spots_available": 10
            },
            {
                "course_name": "DevOps & Cloud Automation Master",
                "start_date": "2026-09-01",
                "end_date": "2026-10-21",
                "spots_available": 6
            },
            {
                "course_name": "Big Data & AI Cloud Integration",
                "start_date": "2026-10-15",
                "end_date": "2026-11-15",
                "spots_available": 15
            }
        ]

    def get_classes(self, course_name: Optional[str] = None, 
                          start_date: Optional[str] = None) -> str:
        filtered_classes = self.classes
        if course_name:
            filtered_classes = [c for c in filtered_classes 
                              if course_name.lower() in c["course_name"].lower()]
        if start_date:
            filtered_classes = [c for c in filtered_classes 
                              if c["start_date"] >= start_date]
        
        if not filtered_classes:
            return f"Nessuna sessione trovata per i criteri specificati. Ecco i workshop Nexis in partenza: {self.classes}"
        
        result = "Prossime sessioni tecniche disponibili:\n"
        for c in filtered_classes:
            result += (f"- {c['course_name']}: {c['start_date']} - {c['end_date']}, "
                      f"Posti riservati rimasti: {c['spots_available']}\n")
        return result


class BookingTool:
    def __init__(self):
        # Slot e date aggiornate al 2026
        self.available_slots = [
            {
                "teacher_id": "T001",
                "teacher_name": "Ing. Rossi (Senior Cloud Architect)",
                "date": "2026-08-25",
                "time": "14:00"
            },
            {
                "teacher_id": "T002",
                "teacher_name": "Ing. Bianchi (DevOps Specialist)",
                "date": "2026-08-28",
                "time": "15:30"
            },
            {
                "teacher_id": "T003",
                "teacher_name": "Ing. Verdi (Cybersecurity Expert)",
                "date": "2026-08-30",
                "time": "16:30"
            },
            {
                "teacher_id": "T004",
                "teacher_name": "Ing. Neri (Data Engineer)",
                "date": "2026-09-01",
                "time": "10:00"
            },
            {
                "teacher_id": "T005",
                "teacher_name": "Ing. Gialli (Solutions Engineer)",
                "date": "2026-09-01",
                "time": "10:00"
            },
            {
                "teacher_id": "T006",
                "teacher_name": "Ing. Marroni (Cloud Consultant)",
                "date": "2026-09-02",
                "time": "09:30"
            },
            {
                "teacher_id": "T007",
                "teacher_name": "Ing. Viola (AI Infrastructure Expert)",
                "date": "2026-09-05",
                "time": "11:00"
            },
            {
                "teacher_id": "T008",
                "teacher_name": "Ing. Rosa (Kubernetes Administrator)",
                "date": "2026-09-10",
                "time": "14:30"
            }
        ]

    def book_consultation(self, date: str, time: str, 
                              teacher_id: Optional[str] = None) -> str:
        
        available = [slot for slot in self.available_slots 
                    if slot["date"] == date and slot["time"] == time]
        
        if teacher_id:
            available = [slot for slot in available 
                        if slot["teacher_id"] == teacher_id]
        
        if not available:
            disp = self.available_slots
            return (f"Nessuna disponibilità Nexis Cloud trovata per la data e l'ora specificate. Ecco tutti gli slot di consulenza tecnica liberi al momento: {disp}")
        
        slot = available[0]
        return (f"Consulenza tecnica confermata con {slot['teacher_name']} "
                f"per il {slot['date']} alle ore {slot['time']}. Riceverai a breve il link della room aziendale.")