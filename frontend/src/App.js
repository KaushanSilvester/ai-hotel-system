import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [rooms, setRooms] = useState([]);
  const [token, setToken] = useState("");

  // 🔹 Get rooms
  useEffect(() => {
    axios.get("http://127.0.0.1:8000/api/rooms/")
      .then(res => setRooms(res.data))
      .catch(err => console.log(err));
  }, []);

  // 🔐 Login
  const login = () => {
    axios.post("http://127.0.0.1:8000/api/login/", {
      username: "silvester",
      password: "1234"
    })
    .then(res => {
      setToken(res.data.access);
      alert("Login Success 🔐");
    })
    .catch(() => alert("Login Failed ❌"));
  };

  // 🛎 Book room
  const bookRoom = (roomId) => {
    axios.post(
      "http://127.0.0.1:8000/api/book/",
      {
        user_name: "Kaushan",
        room: roomId,
        check_in: "2026-04-12",
        check_out: "2026-04-14"
      },
      {
        headers: {
          Authorization: `Bearer ${token}`
        }
      }
    )
    .then(() => alert("Booked Successfully ✅"))
    .catch(() => alert("Login required ❌"));
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>🏨 AI Hotel Reservation System</h1>

      {/* 🔐 Login Button */}
      <button onClick={login} style={{ marginBottom: "20px" }}>
        Login
      </button>

      <h2>Available Rooms</h2>

      {rooms.map(room => (
        <div key={room.id} style={{ border: "1px solid gray", margin: "10px", padding: "10px" }}>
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