import { useState } from "react";
import { sendMessage } from "./api";
import Message from "./Message";

const ChatWindow = () => {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState("");
    const [loading, setLoading] = useState(false);

    const handleSend = async () => {
        if (!input) return;

        const userMessage = { text: input, sender: "user" };
        setMessages((prev) => [...prev, userMessage]);
        setInput("");
        setLoading(true);

        try {
            const response = await sendMessage(input);

            const botMessage = {
                text: response.reply,
                sender: "bot",
            };

            setMessages((prev) => [...prev, botMessage]);
        } catch (error) {
            setMessages((prev) => [
                ...prev,
                { text: "Error connecting to server", sender: "bot" },
            ]);
        }

        setLoading(false);
    };

    return (
        <div style={{ width: "600px", margin: "50px auto" }}>
            <h2>RAG Assistant</h2>

            <div
                style={{
                    border: "1px solid #ddd",
                    padding: "15px",
                    height: "400px",
                    overflowY: "auto",
                    borderRadius: "10px",
                }}
            >
                {messages.map((msg, index) => (
                    <Message key={index} text={msg.text} sender={msg.sender} />
                ))}

                {loading && <p>Thinking...</p>}
            </div>

            <div style={{ marginTop: "10px", display: "flex" }}>
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    style={{ flex: 1, padding: "10px", borderRadius: "5px" }}
                    placeholder="Ask something..."
                />
                <button
                    onClick={handleSend}
                    style={{
                        padding: "10px 20px",
                        marginLeft: "10px",
                        borderRadius: "5px",
                    }}
                >
                    Send
                </button>
            </div>
        </div>
    );
};

export default ChatWindow;