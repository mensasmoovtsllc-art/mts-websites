"use server";

import { spawn } from "node:child_process";

type FormState = {
  status: "idle" | "success" | "error";
  message?: string;
};

const TO = process.env.CONTACT_EMAIL ?? "";
const FROM = process.env.CONTACT_EMAIL ?? "";
const SUBJECTS: Record<string, string> = {
  pilot: "RAW AERO pilot",
  partnership: "Partnership or investment",
  cyber: "Cybersecurity services",
  general: "General inquiry",
};

function oneLine(value: FormDataEntryValue | null, max: number) {
  return String(value ?? "").replace(/[\r\n\t]+/g, " ").trim().slice(0, max);
}

function encodeHeader(text: string) {
  return /^[\x20-\x7E]*$/.test(text)
    ? text
    : `=?UTF-8?B?${Buffer.from(text, "utf8").toString("base64")}?=`;
}

function sendMail(raw: string) {
  return new Promise<void>((resolve, reject) => {
    const proc = spawn("/usr/bin/msmtp", ["-C", "/etc/msmtprc-mts", "-t", "-i"]);
    const timer = setTimeout(() => {
      proc.kill();
      reject(new Error("timeout"));
    }, 15000);
    proc.on("error", (err) => {
      clearTimeout(timer);
      reject(err);
    });
    proc.on("close", (code) => {
      clearTimeout(timer);
      code === 0 ? resolve() : reject(new Error(`msmtp exited ${code}`));
    });
    proc.stdin.end(raw);
  });
}

export async function submitContact(
  _prevState: FormState,
  formData: FormData,
): Promise<FormState> {
  const firstName = oneLine(formData.get("firstName"), 80);
  const lastName = oneLine(formData.get("lastName"), 80);
  const email = oneLine(formData.get("email"), 200);
  const company = oneLine(formData.get("company"), 160);
  const subjectKey = oneLine(formData.get("subject"), 40);
  const message = String(formData.get("message") ?? "").replace(/\r/g, "").trim().slice(0, 5000);

  if (!TO) {
    return { status: "error", message: "The contact form is not set up yet. Please use the email address shown on this page." };
  }
  if (!firstName || !email || !message) {
    return { status: "error", message: "Please fill in your name, email and message." };
  }
  if (!/^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(email)) {
    return { status: "error", message: "Please enter a valid email address." };
  }

  const topic = SUBJECTS[subjectKey] ?? (subjectKey || "General inquiry");
  const name = `${firstName} ${lastName}`.trim();
  const body = [
    "New message from the contact form on www.mensasmoovts.cloud",
    "",
    `Name: ${name}`,
    `Email: ${email}`,
    `Organization: ${company || "-"}`,
    `Topic: ${topic}`,
    "",
    "Message:",
    message,
    "",
    "---",
    `Sent ${new Date().toISOString()}. Reply to this email to answer the sender directly.`,
  ].join("\n");

  const raw = [
    `From: MTS Website <${FROM}>`,
    `To: ${TO}`,
    `Reply-To: ${encodeHeader(name)} <${email}>`,
    `Subject: ${encodeHeader(`MTS website: ${topic} from ${name}`)}`,
    "MIME-Version: 1.0",
    "Content-Type: text/plain; charset=UTF-8",
    "Content-Transfer-Encoding: 8bit",
    "",
    body,
    "",
  ].join("\n");

  try {
    await sendMail(raw);
    return {
      status: "success",
      message: "Thanks for reaching out. Your message has been sent, and we reply within 1-2 business days.",
    };
  } catch {
    return {
      status: "error",
      message: "Your message could not be sent right now. Please use the email address shown on this page instead.",
    };
  }
}
