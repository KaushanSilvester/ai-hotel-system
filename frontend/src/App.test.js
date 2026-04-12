import { render, screen } from "@testing-library/react";
import axios from "axios";
import App from "./App";

jest.mock("axios"); // ✅ MUST be here (top level)

test("renders app title", async () => {
  axios.get.mockResolvedValue({ data: [] });

  render(<App />);

  const title = await screen.findByText(/AI Hotel Reservation System/i);
  expect(title).toBeInTheDocument();
});