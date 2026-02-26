const Message = ({ text, sender }) => {
    return (
        <div
            style={{
                textAlign: sender === "user" ? "right" : "left",
                margin: "10px 0",
            }}
        >
            <div
                style={{
                    display: "inline-block",
                    padding: "10px",
                    borderRadius: "10px",
                    backgroundColor: sender === "user" ? "#007bff" : "#f1f1f1",
                    color: sender === "user" ? "white" : "black",
                    maxWidth: "70%",
                }}
            >
                {text}
            </div>
        </div>
    );
};

export default Message;