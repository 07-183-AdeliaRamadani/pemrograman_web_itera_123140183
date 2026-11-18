"""Contoh polymorphism dengan beberapa metode pembayaran."""


class MetodePembayaran:
    """Parent class yang mendefinisikan antarmuka bayar."""

    def bayar(self, tagihan: int) -> str:
        """Mewajibkan subclass membuat perilaku pembayaran."""
        raise NotImplementedError


class TransferBank(MetodePembayaran):
    """Pembayaran transfer menambah biaya admin."""

    def bayar(self, tagihan: int) -> str:
        return f"Transfer bank: Rp{tagihan + 4_000:,} (termasuk admin)"


class EWallet(MetodePembayaran):
    """Pembayaran e-wallet memberi cashback sederhana."""

    def bayar(self, tagihan: int) -> str:
        return f"E-Wallet: Rp{tagihan:,}, cashback Rp{tagihan * 5 // 100:,}"


if __name__ == "__main__":
    for metode in (TransferBank(), EWallet()):
        print(metode.bayar(100_000))
