"use client";
import dynamic from "next/dynamic";

export const MainContent = dynamic(
  () => import("./main-content").then((m) => ({ default: m.MainContent })),
  { ssr: false }
);
