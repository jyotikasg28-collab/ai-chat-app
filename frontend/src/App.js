import React, { useState } from "react";
import axios from "axios";

function App() {
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);
  const [mode, setMode] = useState("normal");

  const sendMessage = async () => {
    if (!message) return;

    const newChat = [...chat, { user: message, bot: "" }];
    setChat(newChat);

    try {
      const res = await axios.post("http://127.0.0.1:5000/chat", {
        message: message,
        mode: mode
      });

      newChat[newChat.length - 1].bot = res.data.reply;
      setChat([...newChat]);
    } catch (error) {
      newChat[newChat.length - 1].bot = "Error getting response";
      setChat([...newChat]);
    }

    setMessage("");
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>AI Student Assistant</h2>

      {/* Mode Buttons */}
      <div>
        <button onClick={() => setMode("normal")}>Chat</button>
        <button onClick={() => setMode("explain")}>Explain</button>
        <button onClick={() => setMode("summarize")}>Summarize</button>
        <button onClick={() => setMode("notes")}>Notes</button>
      </div>

      <p>Mode: {mode}</p>

      {chat.map((c, index) => (
        <div key={index}>
          <p><b>You:</b> {c.user}</p>
          <p><b>Bot:</b> {c.bot}</p>
        </div>
      ))}

      <input
        type="text"
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="Type a message..."
      />
      <button onClick={sendMessage}>Send</button>
    </div>
  );
}

export default App;