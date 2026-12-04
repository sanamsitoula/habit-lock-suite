package com.habitlock.bedtimebouncer.service
import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.bedtimebouncer.R
class LockShieldActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)
        findViewById<Button>(R.id.btnBribeBouncer)?.setOnClickListener {
            Toast.makeText(this, "Bribe accepted: 10 minutes granted. Logged as late night.", Toast.LENGTH_LONG).show()
            finish()
        }
    }
    override fun onBackPressed() {
        val h = Intent(Intent.ACTION_MAIN).apply { addCategory(Intent.CATEGORY_HOME); flags = Intent.FLAG_ACTIVITY_NEW_TASK }
        startActivity(h); finish()
    }
}
