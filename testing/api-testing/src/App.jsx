import { useEffect } from "react";
import "./App.css";
import signIn from "./auth.js";
import MyComponent from "./accessApis.jsx";

function App() {


	return (
		<>
			<button>Sign in</button>
			<MyComponent/>
			<p>Just Checking</p>
		</>
	);
}

export default App;
