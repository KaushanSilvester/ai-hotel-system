import { useEffect, useMemo, useState } from "react";
import axios from "axios";

function App() {
  // 🔹 API Base URL
  const apiBase = useMemo(
    () => process.env.REACT_APP_API_BASE || "http://127.0.0.1:8000/api",
    []
  );

  // 🔹 State
  const [rooms, setRooms] = useState([]);
  const [token, setToken] = useState(localStorage.getItem("token") || "");
  const [message, setMessage] = useState("");

  const [username, setUsername] = useState("silvester");
  const [password, setPassword] = useState("1234");

  const [checkIn, setCheckIn] = useState("2026-04-12");
  const [checkOut, setCheckOut] = useState("2026-04-14");

  // 🔹 Axios instance
  const api = axios.create({
    baseURL: apiBase,
  });

  // 🔹 Load Rooms
  useEffect(() => {
    api
      .get("/rooms/")
      .then((res) => setRooms(res.data))
      .catch(() =>
        setMessage("❌ Could not load rooms. Start backend server.")
      );
  }, [apiBase]);

  // 🔹 Login
  const login = () => {
    setMessage("");

    api
      .post("/login/", {
        username,
        password,
      })
      .then((res) => {
        const access = res.data.access;
        setToken(access);
        localStorage.setItem("token", access);
        setMessage("✅ Login success");
      })
      .catch(() => setMessage("❌ Login failed"));
  };

  // 🔹 Book Room
  const bookRoom = (roomId) => {
    if (!token) {
      setMessage("⚠️ Please login before booking.");
      return;
    }

    api
      .post(
        "/book/",
        {
          room: roomId,
          check_in: checkIn,
          check_out: checkOut,
        },
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )
      .then(() => setMessage("✅ Booked successfully"))
      .catch((error) => {
        const detail = error.response?.data?.detail;
        setMessage(detail || "❌ Booking failed.");
      });
  };

  // 🔹 Logout
  const logout = () => {
    setToken("");
    localStorage.removeItem("token");
    setMessage("👋 Logged out");
  };

  return (
    <div style={{ padding: "20px", maxWidth: "700px", margin: "auto" }}>
      <h1>AI Hotel Reservation System</h1>

      {/* 🔐 Login */}
      <div style={{ border: "1px solid #ddd", padding: "12px", marginBottom: "20px" }}>
        <h3>Login</h3>

        <input
          placeholder="Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />
        <br /><br />

        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        <br /><br />

        <button onClick={login}>Login</button>
        <button onClick={logout} style={{ marginLeft: "10px" }}>
          Logout
        </button>
      </div>

      {/* 📅 Dates */}
      <div style={{ border: "1px solid #ddd", padding: "12px", marginBottom: "20px" }}>
        <h3>Reservation Dates</h3>

        <label>
          Check-in:
          <input
            type="date"
            value={checkIn}
            onChange={(e) => setCheckIn(e.target.value)}
          />
        </label>
        <br /><br />

        <label>
          Check-out:
          <input
            type="date"
            value={checkOut}
            onChange={(e) => setCheckOut(e.target.value)}
          />
        </label>
      </div>

      {/* 📢 Message */}
      {message && <p>{message}</p>}

      {/* 🏨 Rooms */}
      <h2>Available Rooms</h2>

      {rooms.length === 0 && <p>No rooms found.</p>}

      {rooms.map((room) => (
        <div
          key={room.id}
          style={{
            border: "1px solid gray",
            margin: "10px 0",
            padding: "10px",
          }}
        >
          <p>Type: {room.room_type}</p>
          <p>Price: {room.price}</p>
          <p>Capacity: {room.capacity}</p>

          <button onClick={() => bookRoom(room.id)}>
            Book Room
          </button>
        </div>
      ))}
    </div>
  );
}

export default App;