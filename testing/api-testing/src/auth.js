import { createClient } from "@supabase/supabase-js";

export const SUPABASE_URL = import.meta.env.VITE_SUPABASE_URL;
export const SUPABASE_KEY = import.meta.env.VITE_SUPABASE_KEY;	
export const supabase = createClient(SUPABASE_URL, SUPABASE_KEY);

async function signIn() {
	const { data, error } = await supabase.auth.signInWithOAuth({
		provider: "google",
		options: {
			redirectTo: `${SUPABASE_URL}/auth/v1/authorize`,
		},
	});

	if (error) {
		console.error("Error signing in:", error.message);
		return;
	}

	console.log("User:", data);
}

export default signIn;
