"""
Drishti - Event Data Seed Script
Inserts surveillance events into PostgreSQL for testing the intelligence service.
Simulates 2 cameras (Phone 1, Phone 2) with zones, detections, and alerts.

Usage:
    cd drishti/services/backend
    .venv/Scripts/python ../../scripts/seed_events.py

Environment:
    Reads DATABASE_URL from backend .env or uses default PostgreSQL connection.
"""

import asyncio
import random
import sys
import os
from datetime import datetime, timedelta

# Add backend to path so we can use its DB config
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "services", "backend"))

from app.core.database import init_db, async_session_factory
from app.models.event import Event
from app.models.camera import Camera
from app.models.zone import Zone


# ─── Camera Definitions ───────────────────────────────────────────────
CAMERAS = [
    {"id": 10, "name": "Phone 1", "rtsp_url": "http://192.168.31.9:8080/video", "status": "running"},
    {"id": 11, "name": "Phone 2", "rtsp_url": "http://192.168.31.15:8080/video", "status": "running"},
]

# ─── Zone Definitions ─────────────────────────────────────────────────
ZONES = [
    # Phone 1 zones (general monitoring)
    {"id": 100, "name": "Main Entrance", "zone_type": "loitering", "threshold": 30,
     "camera_id": 10, "points": [[0.1, 0.2], [0.5, 0.2], [0.5, 0.9], [0.1, 0.9]]},
    {"id": 101, "name": "Lobby Area", "zone_type": "loitering", "threshold": 45,
     "camera_id": 10, "points": [[0.5, 0.1], [0.9, 0.1], [0.9, 0.6], [0.5, 0.6]]},
    {"id": 102, "name": "Reception Desk", "zone_type": "loitering", "threshold": 60,
     "camera_id": 10, "points": [[0.3, 0.6], [0.7, 0.6], [0.7, 0.95], [0.3, 0.95]]},

    # Phone 2 zones (restricted area monitoring)
    {"id": 103, "name": "Server Room", "zone_type": "restricted", "threshold": 0,
     "camera_id": 11, "points": [[0.05, 0.05], [0.45, 0.05], [0.45, 0.5], [0.05, 0.5]]},
    {"id": 104, "name": "Equipment Storage", "zone_type": "restricted", "threshold": 0,
     "camera_id": 11, "points": [[0.55, 0.05], [0.95, 0.05], [0.95, 0.5], [0.55, 0.5]]},
    {"id": 105, "name": "Back Corridor", "zone_type": "loitering", "threshold": 20,
     "camera_id": 11, "points": [[0.1, 0.55], [0.9, 0.55], [0.9, 0.95], [0.1, 0.95]]},
]

# ─── People (tracked persons) ─────────────────────────────────────────
PEOPLE = [
    {"face_id": "F0001", "name": "Raman"},
    {"face_id": "F0002", "name": "Arjun"},
    {"face_id": "F0003", "name": "Priya"},
    {"face_id": "F0004", "name": "Vikram"},
    {"face_id": "F0005", "name": "Neha"},
    {"face_id": "F0006", "name": "Rohan"},
    {"face_id": "F0007", "name": "Ananya"},
    {"face_id": None, "name": None},  # Unknown person (no face detected)
    {"face_id": None, "name": None},
]

POSTURES = ["standing", "standing", "standing", "sitting", "walking", "walking"]


def random_bbox():
    x1 = random.randint(50, 400)
    y1 = random.randint(30, 300)
    x2 = x1 + random.randint(80, 200)
    y2 = y1 + random.randint(150, 350)
    return [x1, y1, x2, y2]


def pick_person():
    p = random.choice(PEOPLE)
    track_id = random.randint(1, 500)
    if p["face_id"]:
        return p["face_id"], p["name"], track_id
    return None, f"Track_{track_id}", track_id


def generate_events(base_time: datetime, hours: int = 48):
    """Generate realistic surveillance events over the given time period."""
    events = []
    end_time = base_time

    # Phone 1 zones
    phone1_zones = [z for z in ZONES if z["camera_id"] == 10]
    # Phone 2 zones (restricted)
    phone2_zones = [z for z in ZONES if z["camera_id"] == 11]

    t = base_time - timedelta(hours=hours)

    while t < end_time:
        # ─── Occupancy summaries every 30 seconds ─────────────────────
        person_count = random.randint(0, 8)
        total_unique = random.randint(person_count, person_count + 15)

        zone_occ = {}
        for z in phone1_zones:
            zone_occ[z["name"]] = random.randint(0, min(3, person_count))

        events.append(Event(
            event_type="occupancy_summary",
            timestamp=t,
            camera_id=10,
            severity=1,
            description=f"{person_count} people in frame, {total_unique} total unique tracked",
            metadata_json={
                "person_count": person_count,
                "total_unique_tracks": total_unique,
                "zone_occupancy": zone_occ,
                "frame_size": [1920, 1080],
            },
        ))

        # Phone 2 summary
        pc2 = random.randint(0, 4)
        zone_occ2 = {}
        for z in phone2_zones:
            zone_occ2[z["name"]] = random.randint(0, min(2, pc2))

        events.append(Event(
            event_type="occupancy_summary",
            timestamp=t,
            camera_id=11,
            severity=1,
            description=f"{pc2} people in frame, {pc2 + random.randint(0, 5)} total unique tracked",
            metadata_json={
                "person_count": pc2,
                "total_unique_tracks": pc2 + random.randint(0, 5),
                "zone_occupancy": zone_occ2,
                "frame_size": [1920, 1080],
            },
        ))

        # ─── Zone entries/exits on Phone 1 (every few minutes) ────────
        if random.random() < 0.3:
            zone = random.choice(phone1_zones)
            face_id, pname, tid = pick_person()
            posture = random.choice(POSTURES)

            # Entry
            entry_time = t + timedelta(seconds=random.randint(0, 25))
            events.append(Event(
                event_type="zone_entry",
                timestamp=entry_time,
                camera_id=10,
                zone_id=zone["id"],
                zone_name=zone["name"],
                zone_type=zone["zone_type"],
                face_id=face_id,
                person_name=pname,
                posture=posture,
                severity=4,
                description=f"Person entered {zone['name']}",
                metadata_json={
                    "track_id": tid,
                    "bbox": random_bbox(),
                    "person_count_in_frame": person_count,
                },
            ))

            # Exit after some time
            stay_duration = random.randint(5, 120)
            exit_time = entry_time + timedelta(seconds=stay_duration)
            events.append(Event(
                event_type="zone_exit",
                timestamp=exit_time,
                camera_id=10,
                zone_id=zone["id"],
                zone_name=zone["name"],
                zone_type=zone["zone_type"],
                face_id=face_id,
                person_name=pname,
                posture=posture,
                severity=3,
                description=f"Person left {zone['name']}",
                metadata_json={
                    "track_id": tid,
                    "bbox": random_bbox(),
                    "person_count_in_frame": max(0, person_count - 1),
                },
            ))

            # Loitering alert if stayed too long
            if stay_duration > zone["threshold"] and zone["zone_type"] == "loitering":
                events.append(Event(
                    event_type="loitering_alert",
                    timestamp=entry_time + timedelta(seconds=zone["threshold"] + 1),
                    camera_id=10,
                    zone_id=zone["id"],
                    zone_name=zone["name"],
                    zone_type="loitering",
                    face_id=face_id,
                    person_name=pname,
                    posture=posture,
                    severity=5,
                    loitering_seconds=stay_duration,
                    description=f"Loitering detected in {zone['name']} for {stay_duration}s",
                    metadata_json={
                        "track_id": tid,
                        "bbox": random_bbox(),
                        "loitering_seconds": stay_duration,
                        "threshold": zone["threshold"],
                        "person_count_in_frame": person_count,
                    },
                ))

        # ─── Phone 2: Restricted area events ──────────────────────────
        # Less frequent — restricted areas shouldn't have constant traffic
        if random.random() < 0.08:
            zone = random.choice([z for z in phone2_zones if z["zone_type"] == "restricted"])
            face_id, pname, tid = pick_person()
            posture = random.choice(POSTURES)

            breach_time = t + timedelta(seconds=random.randint(0, 25))

            # Zone entry
            events.append(Event(
                event_type="zone_entry",
                timestamp=breach_time,
                camera_id=11,
                zone_id=zone["id"],
                zone_name=zone["name"],
                zone_type="restricted",
                face_id=face_id,
                person_name=pname,
                posture=posture,
                severity=4,
                description=f"Person entered {zone['name']}",
                metadata_json={
                    "track_id": tid,
                    "bbox": random_bbox(),
                    "person_count_in_frame": pc2,
                },
            ))

            # Restricted breach alert
            events.append(Event(
                event_type="restricted_breach",
                timestamp=breach_time + timedelta(seconds=1),
                camera_id=11,
                zone_id=zone["id"],
                zone_name=zone["name"],
                zone_type="restricted",
                face_id=face_id,
                person_name=pname,
                posture=posture,
                severity=9,
                description=f"RESTRICTED AREA BREACH in {zone['name']}. Immediate action required.",
                metadata_json={
                    "track_id": tid,
                    "bbox": random_bbox(),
                    "person_count_in_frame": pc2,
                },
            ))

            # Exit after brief time
            exit_delay = random.randint(3, 30)
            events.append(Event(
                event_type="zone_exit",
                timestamp=breach_time + timedelta(seconds=exit_delay),
                camera_id=11,
                zone_id=zone["id"],
                zone_name=zone["name"],
                zone_type="restricted",
                face_id=face_id,
                person_name=pname,
                posture=posture,
                severity=3,
                description=f"Person left {zone['name']}",
                metadata_json={
                    "track_id": tid,
                    "bbox": random_bbox(),
                    "person_count_in_frame": max(0, pc2 - 1),
                },
            ))

        # ─── Phone 2: Back Corridor loitering ─────────────────────────
        if random.random() < 0.12:
            corridor = next(z for z in phone2_zones if z["name"] == "Back Corridor")
            face_id, pname, tid = pick_person()
            posture = random.choice(POSTURES)
            entry_t = t + timedelta(seconds=random.randint(0, 25))
            stay = random.randint(10, 90)

            events.append(Event(
                event_type="zone_entry",
                timestamp=entry_t,
                camera_id=11,
                zone_id=corridor["id"],
                zone_name=corridor["name"],
                zone_type="loitering",
                face_id=face_id,
                person_name=pname,
                posture=posture,
                severity=4,
                description=f"Person entered {corridor['name']}",
                metadata_json={"track_id": tid, "bbox": random_bbox(), "person_count_in_frame": pc2},
            ))

            if stay > corridor["threshold"]:
                events.append(Event(
                    event_type="loitering_alert",
                    timestamp=entry_t + timedelta(seconds=corridor["threshold"] + 1),
                    camera_id=11,
                    zone_id=corridor["id"],
                    zone_name=corridor["name"],
                    zone_type="loitering",
                    face_id=face_id,
                    person_name=pname,
                    posture=posture,
                    severity=5,
                    loitering_seconds=stay,
                    description=f"Loitering detected in {corridor['name']} for {stay}s",
                    metadata_json={
                        "track_id": tid, "bbox": random_bbox(),
                        "loitering_seconds": stay, "threshold": corridor["threshold"],
                        "person_count_in_frame": pc2,
                    },
                ))

            events.append(Event(
                event_type="zone_exit",
                timestamp=entry_t + timedelta(seconds=stay),
                camera_id=11,
                zone_id=corridor["id"],
                zone_name=corridor["name"],
                zone_type="loitering",
                face_id=face_id,
                person_name=pname,
                posture=posture,
                severity=3,
                description=f"Person left {corridor['name']}",
                metadata_json={"track_id": tid, "bbox": random_bbox(), "person_count_in_frame": max(0, pc2 - 1)},
            ))

        # ─── Identity resolved events (face recognition) ──────────────
        if random.random() < 0.15:
            face_id, pname, tid = pick_person()
            if face_id:  # only for known people
                events.append(Event(
                    event_type="state_change",
                    timestamp=t + timedelta(seconds=random.randint(0, 25)),
                    camera_id=random.choice([10, 11]),
                    face_id=face_id,
                    person_name=pname,
                    posture=random.choice(POSTURES),
                    severity=3,
                    description=f"Identity resolved: Track_{tid} -> {face_id}",
                    metadata_json={"track_id": tid, "bbox": random_bbox()},
                ))

        # ─── Posture change events ────────────────────────────────────
        if random.random() < 0.1:
            face_id, pname, tid = pick_person()
            old_pose = random.choice(["standing", "walking"])
            new_pose = random.choice(["sitting", "lying"])
            events.append(Event(
                event_type="state_change",
                timestamp=t + timedelta(seconds=random.randint(0, 25)),
                camera_id=random.choice([10, 11]),
                face_id=face_id,
                person_name=pname,
                posture=new_pose,
                severity=3,
                description=f"Posture changed: {old_pose} -> {new_pose}",
                metadata_json={"track_id": tid, "bbox": random_bbox()},
            ))

        # Advance time by 30 seconds (matching summary interval)
        t += timedelta(seconds=30)

    return events


async def seed():
    await init_db()

    async with async_session_factory() as session:
        # ─── Insert cameras ───────────────────────────────────────────
        from sqlalchemy import select, text

        for cam_data in CAMERAS:
            existing = await session.execute(
                select(Camera).where(Camera.name == cam_data["name"])
            )
            if existing.scalar_one_or_none():
                print(f"  Camera '{cam_data['name']}' already exists, skipping")
                continue
            cam = Camera(
                name=cam_data["name"],
                rtsp_url=cam_data["rtsp_url"],
                status=cam_data["status"],
            )
            session.add(cam)
        await session.flush()

        # Get actual camera IDs
        result = await session.execute(select(Camera).where(Camera.name.in_(["Phone 1", "Phone 2"])))
        cams = {c.name: c.id for c in result.scalars().all()}
        print(f"  Cameras: {cams}")

        cam1_id = cams.get("Phone 1", 10)
        cam2_id = cams.get("Phone 2", 11)

        # ─── Insert zones ─────────────────────────────────────────────
        for zone_data in ZONES:
            existing = await session.execute(
                select(Zone).where(Zone.name == zone_data["name"])
            )
            if existing.scalar_one_or_none():
                print(f"  Zone '{zone_data['name']}' already exists, skipping")
                continue

            real_cam_id = cam1_id if zone_data["camera_id"] == 10 else cam2_id
            z = Zone(
                name=zone_data["name"],
                zone_type=zone_data["zone_type"],
                threshold=zone_data["threshold"],
                camera_id=real_cam_id,
                points=zone_data["points"],
            )
            session.add(z)
        await session.flush()

        # Get actual zone IDs
        result = await session.execute(select(Zone))
        zone_map = {z.name: z.id for z in result.scalars().all()}
        print(f"  Zones: {zone_map}")

        # ─── Generate and insert events ───────────────────────────────
        now = datetime.utcnow()
        print(f"  Generating events for last 48 hours (ending {now.isoformat()})...")
        events = generate_events(now, hours=48)

        # Fix camera_id and zone_id references to use real DB IDs
        for evt in events:
            if evt.camera_id == 10:
                evt.camera_id = cam1_id
            elif evt.camera_id == 11:
                evt.camera_id = cam2_id
            if evt.zone_name and evt.zone_name in zone_map:
                evt.zone_id = zone_map[evt.zone_name]

        # Sort by timestamp
        events.sort(key=lambda e: e.timestamp)

        # Insert in batches
        batch_size = 200
        for i in range(0, len(events), batch_size):
            batch = events[i:i + batch_size]
            session.add_all(batch)
            await session.flush()
            print(f"  Inserted batch {i // batch_size + 1} ({len(batch)} events)")

        await session.commit()

        # ─── Print summary ────────────────────────────────────────────
        result = await session.execute(
            text("SELECT event_type, COUNT(*) FROM events GROUP BY event_type ORDER BY COUNT(*) DESC")
        )
        print("\n  Event Summary:")
        print("  " + "-" * 45)
        total = 0
        for event_type, count in result.fetchall():
            print(f"  {event_type:<25} {count:>6}")
            total += count
        print("  " + "-" * 45)
        print(f"  {'TOTAL':<25} {total:>6}")

        result = await session.execute(text("SELECT MIN(timestamp), MAX(timestamp) FROM events"))
        row = result.fetchone()
        print(f"\n  Time range: {row[0]} → {row[1]}")


if __name__ == "__main__":
    print("\n  Drishti Event Seed Script")
    print("  " + "=" * 45)
    asyncio.run(seed())
    print("\n  Done! Events seeded successfully.\n")
