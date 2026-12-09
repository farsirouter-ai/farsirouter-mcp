#!/usr/bin/env node
// Stdio bridge to the hosted FarsiRouter MCP server. Each JSON-RPC line read
// from stdin is posted to the server and its answer is written to stdout.
// FARSIROUTER_API_KEY is optional; only the get_balance tool needs it.

"use strict"

const { createInterface } = require("node:readline")
const { version } = require("../package.json")

const URL = "https://farsirouter.ir/mcp"
const TIMEOUT_MS = 60_000

if (process.argv.includes("--version")) {
  console.log(version)
  process.exit(0)
}

let protocolVersion = null

function headers() {
  const h = {
    "content-type": "application/json",
    accept: "application/json, text/event-stream",
    "user-agent": `farsirouter-mcp-npm/${version}`,
  }
  const key = (process.env.FARSIROUTER_API_KEY || "").trim()
  if (key) h.authorization = `Bearer ${key}`
  if (protocolVersion) h["mcp-protocol-version"] = protocolVersion
  return h
}

const write = (message) => process.stdout.write(JSON.stringify(message) + "\n")
const failure = (id, code, message) => ({ jsonrpc: "2.0", id, error: { code, message } })

async function forward(line) {
  let message
  try {
    message = JSON.parse(line)
  } catch {
    write(failure(null, -32700, "Parse error"))
    return
  }
  // A notification has no id and must get no answer, not even an error.
  const expectsAnswer = Array.isArray(message) || (message && message.id !== undefined && message.method !== undefined)
  const id = expectsAnswer && !Array.isArray(message) ? message.id : null
  try {
    const response = await fetch(URL, {
      method: "POST",
      headers: headers(),
      body: line,
      signal: AbortSignal.timeout(TIMEOUT_MS),
    })
    const text = await response.text()
    if (!expectsAnswer || !text) return
    let answer
    try {
      answer = JSON.parse(text)
    } catch {
      write(failure(id, -32000, `The FarsiRouter MCP server answered HTTP ${response.status}.`))
      return
    }
    // Errors raised before the message was read (429, 413) carry no id.
    if (!Array.isArray(answer) && answer.id == null) answer.id = id
    if (!Array.isArray(message) && message.method === "initialize" && answer.result) {
      protocolVersion = answer.result.protocolVersion || null
    }
    write(answer)
  } catch (error) {
    if (expectsAnswer) write(failure(id, -32000, `Could not reach ${URL}: ${error.message}`))
  }
}

// One message at a time, so answers keep the order of the requests.
async function main() {
  for await (const line of createInterface({ input: process.stdin, crlfDelay: Infinity })) {
    if (line.trim()) await forward(line)
  }
}

main()
