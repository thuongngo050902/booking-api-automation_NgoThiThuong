package booking.support;

/** Một khoảng ngày ở: ngày nhận phòng và ngày trả phòng. */
public record Stay(String checkin, String checkout) {

    /** Hai khoảng ngày có chung ít nhất một đêm. Ngày trả phòng không tính là một đêm. */
    public boolean overlaps(Stay other) {
        return checkin.compareTo(other.checkout) < 0 && other.checkin.compareTo(checkout) < 0;
    }

    /** Cách ghi khoảng ngày trong report. */
    @Override
    public String toString() {
        return checkin + " đến " + checkout;
    }
}
