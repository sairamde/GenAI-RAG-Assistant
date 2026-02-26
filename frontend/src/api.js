import axios from "axios";

const API = axios.create({
    baseURL: "http://127.0.0.1:8000",
});

export const sendMessage = async (message) => {
    const response = await API.post("/api/chat", {
        sessionId: "123",
        message: message,
    });

    return response.data;
};