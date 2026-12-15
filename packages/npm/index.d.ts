export const ALPHABET: string;
export const MAX_DOT: number;
export function base27Encode(text: string): Int8Array;
export function base27Decode(trits: ArrayLike<number>): string;
export function pack(trits: ArrayLike<number>): Uint8Array;
export function unpack(data: ArrayLike<number>, n: number): Int8Array;
export function dot(x: ArrayLike<number>, w: ArrayLike<number>): number;
export function packedDot(x: ArrayLike<number>, w: ArrayLike<number>): number;
export interface Oracle { VERSION: string; fromCqn(source:string): {cvss:string} }
export interface IR {schema:string;oracle_sha256:string|null;mode:string;source:string;cvss:string}
export function encode(source:string,oracle:Oracle): IR;
