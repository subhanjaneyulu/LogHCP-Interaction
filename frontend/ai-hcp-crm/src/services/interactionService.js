import axios from "axios";

const API = "http://127.0.0.1:8000";

export const saveInteraction = async (formData) => {
  const response = await axios.post(
    `${API}/interactions/`,
    formData
  );

  return response.data;
};