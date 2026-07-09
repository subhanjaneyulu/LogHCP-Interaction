import { createSlice } from "@reduxjs/toolkit";

const initialState = {
  formData: {
    hcp_name: "",
    interaction_type: "Meeting",
    interaction_date: "",
    interaction_time: "",
    attendees: [],
    topics_discussed: [],
    materials_shared: [],
    samples_distributed: [],
    sentiment: "",
    outcome: "",
    follow_up_actions: [],
    discussion_summary: "",
    ai_suggested_followups: [],
    validation_errors: [],
    clarification_questions: [],
  },
};

const interactionSlice = createSlice({
  name: "interaction",

  initialState,

  reducers: {
    setFormData: (state, action) => {
      state.formData = {
        ...state.formData,
        ...action.payload,
      };
    },

    clearForm: (state) => {
      state.formData = initialState.formData;
    },
  },
});

export const { setFormData, clearForm } = interactionSlice.actions;

export default interactionSlice.reducer;